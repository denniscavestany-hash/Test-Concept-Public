# Branching Strategy

## Purpose
Git branching strategy and workflow.

## Branch Types

### Main Branches
- **main**: Production-ready code
- **develop**: Integration branch for features

### Supporting Branches
- **feature/**: New features (`feature/feature-name`)
- **bugfix/**: Bug fixes (`bugfix/bug-description`)
- **hotfix/**: Critical production fixes (`hotfix/issue-description`)
- **release/**: Release preparation (`release/v1.0.0`)

## Workflow
1. Create feature branch from `develop`
2. Develop and test feature
3. Create pull request to `develop`
4. Code review and approval
5. Merge to `develop`
6. Release from `develop` to `main`

## Best Practices
- Keep branches short-lived
- Delete branches after merge
- Use descriptive branch names
- Rebase before merging
