## ✅ GitHub Action: Auto-comment when `chatGPT assigned` label is added

Create this file in your repo:

`/.github/workflows/chatgpt-assigned.yml`

```yaml
name: ChatGPT issue assignee comment

on:
  issues:
    types: [labeled]

permissions:
  issues: write

jobs:
  comment_with_chatgpt:
    if: ${{ github.event.label.name == 'chatGPT assigned' }}
    runs-on: ubuntu-latest

    env:
      OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
      # Optional: set OPENAI_MODEL as a repo secret (e.g., "gpt-5").
      # Defaults to "gpt-5" if not provided.
      OPENAI_MODEL: ${{ secrets.OPENAI_MODEL }}

    steps:
      - name: Validate secrets
        run: |
          if [ -z "${OPENAI_API_KEY}" ]; then
            echo "Missing OPENAI_API_KEY secret"
            exit 1
          fi

      - name: Build prompt from issue context
        id: prompt
        run: |
          ISSUE_TITLE="${{ github.event.issue.title }}"
          ISSUE_BODY="${{ github.event.issue.body }}"
          ISSUE_URL="${{ github.event.issue.html_url }}"
          ISSUE_NUMBER="${{ github.event.issue.number }}"
          REPO="${{ github.repository }}"

          cat > prompt.txt << 'EOF'
You are the assignee for this GitHub issue. Produce a single GitHub comment in Markdown with:

1) Status summary (what you understand the task to be)
2) Proposed approach (phased)
3) Risks / assumptions / security notes
4) Concrete next actions (checklist)
5) Acceptance criteria (Definition of Done)

Be concise, engineering-focused, and actionable.
EOF

          {
            echo ""
            echo "## Issue Context"
            echo "- Repo: ${REPO}"
            echo "- Issue: #${ISSUE_NUMBER} — ${ISSUE_TITLE}"
            echo "- URL: ${ISSUE_URL}"
            echo ""
            echo "### Description"
            echo "${ISSUE_BODY}"
          } >> prompt.txt

          echo "prompt_path=prompt.txt" >> "$GITHUB_OUTPUT"

      - name: Call OpenAI (Responses API)
        id: openai
        run: |
          MODEL="${OPENAI_MODEL:-gpt-5}"

          jq -n --rawfile p "${{ steps.prompt.outputs.prompt_path }}" --arg model "$MODEL" '{
            model: $model,
            input: $p
          }' > request.json

          curl -sS https://api.openai.com/v1/responses \
            -H "Content-Type: application/json" \
            -H "Authorization: Bearer '"$OPENAI_API_KEY"'" \
            --data-binary @request.json > response.json

          TEXT="$(jq -r '
            (
              .output[0].content[0].text
              // .output_text
              // empty
            )
          ' response.json)"

          if [ -z "$TEXT" ] || [ "$TEXT" = "null" ]; then
            echo "Could not extract text from response. Raw response:"
            cat response.json
            exit 1
          fi

          printf "%s" "$TEXT" > comment.md
          echo "comment_path=comment.md" >> "$GITHUB_OUTPUT"

      - name: Post comment to GitHub issue
        run: |
          gh api \
            -X POST \
            "repos/${{ github.repository }}/issues/${{ github.event.issue.number }}/comments" \
            -f body="$(cat ${{ steps.openai.outputs.comment_path }})"
        env:
          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```

### Required repo setup
1. Add a repo secret: `OPENAI_API_KEY`
2. (Optional) Add a repo secret: `OPENAI_MODEL` (e.g., `gpt-5`)
3. Ensure GitHub Actions are enabled for the repo

### What this does
Whenever you add the label **`chatGPT assigned`** to an issue, the workflow runs and posts a single assignee-style Markdown comment back to the issue.
