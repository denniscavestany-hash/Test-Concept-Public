# Test-Concept-Public

## Overview
Public repository to test concepts and demonstrate best practices for repository structure and organization.

## Quickstart

### Prerequisites
- Git
- Your development environment dependencies

### Setup
```bash
# Clone the repository
git clone https://github.com/denniscavestany-hash/Test-Concept-Public.git
cd Test-Concept-Public

# Run setup script
./scripts/setup.sh

# Run tests to verify installation
./scripts/test.sh
```

## Repository Structure

```
├── .github/              # GitHub configuration
│   ├── workflows/        # GitHub Actions workflows
│   ├── ISSUE_TEMPLATE/   # Issue templates
│   └── CODEOWNERS        # Code ownership rules
├── .copilot/             # AI assistant instructions and prompts
│   ├── instructions/     # General instructions
│   ├── prompts/          # Prompt templates
│   ├── runbooks/         # Operational runbooks
│   └── context/          # Domain context
├── docs/                 # Documentation
│   ├── architecture/     # Architecture documentation
│   ├── adr/              # Architecture Decision Records
│   ├── standards/        # Coding and process standards
│   └── onboarding.md     # Onboarding guide
├── scripts/              # Utility scripts
├── src/                  # Source code
└── tests/                # Test files
```

## Development

### Running Tests
```bash
./scripts/test.sh
```

### Linting
```bash
./scripts/lint.sh
```

### Building
See project-specific documentation for build instructions.

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

## Documentation
- [Architecture Overview](docs/architecture/overview.md)
- [Coding Standards](docs/standards/coding-standards.md)
- [Onboarding Guide](docs/onboarding.md)

## License
See LICENSE file for details.
