# Contributing to HiTechnic TETRIX Controller Library

First off, thank you for considering contributing to this project! 🎉

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the existing issues to avoid duplicates. When creating a bug report, include as many details as possible:

- **Use a clear and descriptive title**
- **Describe the exact steps to reproduce the problem**
- **Provide specific examples**
- **Describe the behavior you observed and what you expected**
- **Include hardware setup details**
- **Include log output with `--verbose` flag**

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion:

- **Use a clear and descriptive title**
- **Provide a step-by-step description of the suggested enhancement**
- **Provide specific examples to demonstrate the steps**
- **Describe the current behavior and the expected behavior**
- **Explain why this enhancement would be useful**

### Pull Requests

1. Fork the repo and create your branch from `main`
2. If you've added code that should be tested, add tests
3. If you've changed APIs, update the documentation
4. Ensure the test suite passes
5. Make sure your code follows the existing style
6. Issue that pull request!

## Development Setup

```bash
git clone https://github.com/yourusername/hitechnic-tetrix-controller.git
cd hitechnic-tetrix-controller
pip install -r requirements.txt
pip install -r ardupilot/requirements.txt  # If working on ArduPilot integration
```

## Testing

### Hardware Tests
```bash
python3 examples/full_robot_control.py
python3 examples/servo_control.py
```

### ArduPilot Tests
```bash
python3 ardupilot/examples/test_mavlink_connection.py
```

## Code Style

- Follow PEP 8 style guide
- Use descriptive variable names
- Add docstrings to all functions and classes
- Keep functions focused and concise
- Add comments for complex logic

## Commit Messages

- Use the present tense ("Add feature" not "Added feature")
- Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit the first line to 72 characters or less
- Reference issues and pull requests liberally after the first line

## Documentation

- Update README.md with details of changes to the interface
- Update API documentation for new methods
- Add examples for new features
- Keep code comments up to date

## Community

- Be respectful and inclusive
- Follow the code of conduct
- Help others learn and grow

Thank you for contributing! 🚀
