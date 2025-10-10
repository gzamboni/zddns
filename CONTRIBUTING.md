# Contributing to ZDDNS

Thank you for your interest in contributing to ZDDNS! This document provides guidelines and instructions for contributing to this project.

## Code of Conduct

By participating in this project, you agree to abide by our [Code of Conduct](CODE_OF_CONDUCT.md). Please read it before contributing.

## How Can I Contribute?

### Reporting Bugs

Before creating a bug report, please check the existing issues to see if the problem has already been reported. If it has and the issue is still open, add a comment to the existing issue instead of opening a new one.

When creating a bug report, please include as much detail as possible:

- Use a clear and descriptive title
- Describe the exact steps to reproduce the problem
- Describe the behavior you observed and what you expected to see
- Include screenshots if possible
- Include details about your environment (OS, Python version, etc.)

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion:

- Use a clear and descriptive title
- Provide a detailed description of the suggested enhancement
- Explain why this enhancement would be useful to most ZDDNS users
- List any alternatives you've considered

### Pull Requests

- Fill in the required template
- Follow the Python style guide (PEP 8)
- Include tests for new features or bug fixes
- Update documentation as needed
- End all files with a newline

## Development Workflow

1. Fork the repository
2. Clone your fork: `git clone https://github.com/your-username/zddns.git`
3. Set up the development environment:
   ```bash
   cd zddns
   pip install poetry
   poetry install
   ```
4. Create a new branch: `git checkout -b feature/your-feature-name`
5. Make your changes
6. Run tests: `poetry run pytest`
7. Run linting: `poetry run black zddns tests && poetry run isort zddns tests && poetry run mypy zddns`
8. Commit your changes: `git commit -m "Add your feature description"`
9. Push to your fork: `git push origin feature/your-feature-name`
10. Create a pull request

## Style Guide

This project follows the PEP 8 style guide for Python code. We use the following tools to enforce code style:

- [Black](https://black.readthedocs.io/) for code formatting
- [isort](https://pycqa.github.io/isort/) for import sorting
- [mypy](https://mypy.readthedocs.io/) for type checking

## Testing

Please write tests for new features or bug fixes. We use pytest for testing.

## Documentation

Update documentation when necessary. This includes:

- README.md
- Docstrings
- Comments in code
- Any other relevant documentation

## License

By contributing to ZDDNS, you agree that your contributions will be licensed under the project's MIT license.