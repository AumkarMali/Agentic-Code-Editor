# Contributing to Self-Correcting Agent

Thank you for your interest in contributing to this project! This document provides guidelines and information for contributors.

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- Git
- Basic understanding of agentic AI concepts

### Development Setup

1. **Fork and clone the repository:**
   ```bash
   git clone https://github.com/yourusername/self-correcting-agent.git
   cd self-correcting-agent
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run tests to ensure everything works:**
   ```bash
   python -m scripts.run_task --task two_sum
   ```

## 📝 How to Contribute

### Types of Contributions

1. **🐛 Bug Fixes**: Fix issues and improve reliability
2. **✨ New Features**: Add new capabilities or agents
3. **📚 Documentation**: Improve docs, examples, and guides
4. **🧪 New Tasks**: Add interesting programming challenges
5. **🔧 Improvements**: Performance, security, or code quality

### Contribution Process

1. **Create an issue** (optional but recommended for larger changes)
2. **Fork the repository**
3. **Create a feature branch:**
   ```bash
   git checkout -b feature/your-feature-name
   ```
4. **Make your changes**
5. **Test your changes:**
   ```bash
   python -m scripts.run_task --task two_sum
   ```
6. **Commit with a clear message:**
   ```bash
   git commit -m "Add: description of your changes"
   ```
7. **Push to your fork:**
   ```bash
   git push origin feature/your-feature-name
   ```
8. **Create a Pull Request**

## 🧪 Adding New Tasks

### Task Structure
```
tasks/your_task/
├── spec.md          # Task specification
├── src/
│   └── solution.py  # Target solution (can be empty initially)
└── tests/
    └── test_*.py    # Test cases
```

### Task Specification Template
```markdown
# Task Name

## Description
Brief description of what needs to be implemented.

## Requirements
- Requirement 1
- Requirement 2
- Requirement 3

## Constraints
- Time complexity: O(n)
- Space complexity: O(1)
- Handle edge cases: X, Y, Z

## Examples
Input: [example]
Output: [expected output]
```

### Test Case Guidelines
- Include basic functionality tests
- Add edge case tests
- Test error conditions
- Ensure comprehensive coverage

## 🔧 Code Style Guidelines

### Python Style
- Follow PEP 8 conventions
- Use type hints where appropriate
- Write docstrings for functions and classes
- Keep functions focused and single-purpose

### Example:
```python
def example_function(param: str) -> bool:
    """
    Brief description of what the function does.
    
    Args:
        param: Description of the parameter
        
    Returns:
        Description of the return value
        
    Raises:
        ValueError: When parameter is invalid
    """
    if not param:
        raise ValueError("Parameter cannot be empty")
    
    return True
```

## 🧪 Testing Guidelines

### Running Tests
```bash
# Test specific task
python -m scripts.run_task --task your_task

# Test with verbose output
python -m scripts.run_task --task your_task --max-attempts 1

# Test all available tasks
for task in tasks/*/; do
    python -m scripts.run_task --task $(basename "$task")
done
```

### Test Requirements
- All tests should pass
- Generated solutions should be efficient
- Error handling should be robust
- Code should be readable and well-documented

## 📚 Documentation Guidelines

### README Updates
- Update installation instructions if dependencies change
- Add new tasks to the examples section
- Update configuration options
- Include new features in the features list

### Code Documentation
- Add docstrings to new functions and classes
- Include type hints for better code clarity
- Add comments for complex logic
- Update existing documentation when modifying code

## 🐛 Bug Reports

### Before Reporting
1. Check existing issues
2. Test with the latest version
3. Verify the bug is reproducible

### Bug Report Template
```markdown
**Bug Description**
Clear description of the bug.

**Steps to Reproduce**
1. Step 1
2. Step 2
3. Step 3

**Expected Behavior**
What should happen.

**Actual Behavior**
What actually happens.

**Environment**
- OS: [e.g., Windows 10, macOS 12, Ubuntu 20.04]
- Python version: [e.g., 3.9.7]
- LLM provider: [e.g., mock, openai, anthropic]

**Additional Context**
Any other relevant information.
```

## ✨ Feature Requests

### Feature Request Template
```markdown
**Feature Description**
Clear description of the requested feature.

**Use Case**
Why this feature would be useful.

**Proposed Implementation**
How you think this could be implemented.

**Alternatives**
Other ways to achieve the same goal.

**Additional Context**
Any other relevant information.
```

## 🔒 Security Considerations

### Code Execution
- All code execution happens in isolated sandboxes
- Temporary files are automatically cleaned up
- Timeouts prevent infinite loops
- Input validation prevents malicious code

### API Keys
- Never commit API keys to the repository
- Use environment variables for configuration
- Provide example configuration files

## 📞 Getting Help

### Communication Channels
- **GitHub Issues**: For bugs and feature requests
- **GitHub Discussions**: For questions and general discussion
- **Pull Requests**: For code contributions

### Response Times
- We aim to respond to issues within 48 hours
- Pull requests are typically reviewed within 1 week
- Critical bugs are prioritized for quick fixes

## 🎯 Development Roadmap

### Current Priorities
1. **Performance Optimization**: Faster execution and better resource usage
2. **Language Support**: Extend beyond Python to other programming languages
3. **Advanced Agents**: More sophisticated planning and criticism capabilities
4. **User Interface**: Web interface for easier interaction
5. **Integration**: IDE plugins and CI/CD integration

### Future Ideas
- Multi-language support (JavaScript, Java, C++, etc.)
- Advanced debugging capabilities
- Integration with popular IDEs
- Cloud deployment options
- Collaborative coding features

## 📄 License

By contributing to this project, you agree that your contributions will be licensed under the MIT License.

## 🙏 Recognition

Contributors will be recognized in:
- CONTRIBUTORS.md file
- Release notes
- Project documentation

Thank you for contributing to the Self-Correcting Agent project! 🚀
