# Contributing Guide

Thank you for contributing to this project! This guide will help you get started.

## Branching Strategy

We follow a Git Flow branching model:

### Branch Types
- **main**: Production-ready code
- **develop**: Integration branch for features
- **feature/[name]**: New features
- **bugfix/[name]**: Bug fixes
- **hotfix/[name]**: Critical production fixes

### Workflow
1. Create a feature branch from `develop`
2. Make your changes
3. Ensure tests pass
4. Submit a pull request to `develop`
5. Wait for code review
6. Address feedback
7. Merge after approval

## Pull Request Process

### Before Submitting
- [ ] Run tests: `./scripts/test.sh`
- [ ] Run linter: `./scripts/lint.sh`
- [ ] Update documentation if needed
- [ ] Add/update tests for your changes
- [ ] Write clear commit messages

### PR Guidelines
- Use the pull request template
- Link related issues
- Provide clear description of changes
- Keep PRs focused and small
- Respond to review feedback promptly

### Code Review
- At least one approval required
- All CI checks must pass
- No merge conflicts
- Follow coding standards

## Coding Standards

### General Principles
- Write clean, readable code
- Follow DRY (Don't Repeat Yourself)
- Keep functions small and focused
- Use meaningful variable names
- Comment complex logic

### Style Guide
See [Coding Standards](docs/standards/coding-standards.md) for detailed guidelines.

### Testing
- Write unit tests for new features
- Maintain or improve code coverage
- Test edge cases and error conditions

## Commit Messages

### Format
```
type(scope): Brief description

Detailed explanation if needed

Fixes #123
```

### Types
- **feat**: New feature
- **fix**: Bug fix
- **docs**: Documentation changes
- **style**: Code style changes (formatting)
- **refactor**: Code refactoring
- **test**: Test changes
- **chore**: Build/tooling changes

## Getting Help

- Check the [documentation](docs/)
- Review existing issues and PRs
- Ask questions in pull request comments
- Reach out to maintainers

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers
- Provide constructive feedback
- Focus on the code, not the person

## License

By contributing, you agree that your contributions will be licensed under the project's license.
