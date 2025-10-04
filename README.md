# 🤖 Self-Correcting Agent Code Editor

An autonomous AI system that generates, tests, and fixes code through iterative self-correction using multiple specialized agents.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/Tests-Passing-brightgreen.svg)](#)

## 🌟 Features

- **🧠 Multi-Agent Architecture**: Specialized agents for planning, coding, testing, and criticism
- **🔄 Self-Correction Loop**: Automatically iterates until tests pass
- **🛡️ Secure Execution**: Isolated sandbox environment for code testing
- **🔌 Multi-LLM Support**: OpenAI GPT, Anthropic Claude, or mock mode
- **📊 Detailed Logging**: Complete attempt history and failure analysis
- **⚡ Fast Execution**: Efficient O(n) solutions with comprehensive test coverage

## 🏗️ Architecture

```
┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐
│ Planner │───▶│  Coder  │───▶│ Sandbox │───▶│ Critic  │
└─────────┘    └─────────┘    └─────────┘    └─────────┘
     │              │              │              │
     ▼              ▼              ▼              ▼
┌─────────────────────────────────────────────────────┐
│                Controller Loop                      │
└─────────────────────────────────────────────────────┘
```

### Agent Responsibilities

- **🎯 Planner**: Analyzes task specifications and creates implementation plans
- **💻 Coder**: Generates Python code based on specs and failure traces
- **🔍 Critic**: Reviews failing tests and provides targeted corrections
- **🧪 Sandbox**: Safely executes tests in isolated environments
- **🎮 Controller**: Orchestrates the self-correction loop

## 🚀 Quick Start

### Installation

```bash
git clone https://github.com/yourusername/self-correcting-agent.git
cd self-correcting-agent
pip install -r requirements.txt
```

### Basic Usage

```bash
# Run the default two_sum task
python -m scripts.run_task

# Run a specific task with custom attempts
python -m scripts.run_task --task two_sum --max-attempts 5
```

### Configuration

Copy the environment template and configure your LLM provider:

```bash
cp env.example .env
# Edit .env with your API keys
```

**LLM Providers:**
- `mock` (default): Hardcoded responses for testing
- `openai`: GPT models (requires `OPENAI_API_KEY`)
- `anthropic`: Claude models (requires `ANTHROPIC_API_KEY`)

## 📁 Project Structure

```
├── agent/                    # Core agent modules
│   ├── controller.py        # Main orchestration logic
│   ├── planner.py          # Task planning agent
│   ├── coder.py            # Code generation agent
│   ├── critic.py           # Code review agent
│   ├── sandbox.py          # Test execution environment
│   ├── llm.py              # LLM abstraction layer
│   ├── state.py            # Agent state management
│   └── prompts/            # Agent-specific prompts
├── tasks/                   # Task definitions
│   └── two_sum/           # Example task
│       ├── spec.md        # Task specification
│       ├── src/           # Solution directory
│       └── tests/         # Test cases
├── outputs/                # Generated artifacts
│   └── runs/              # Timestamped run results
└── scripts/               # Execution scripts
```

## 🎯 Example: Two Sum Problem

**Task Specification:**
```markdown
Implement function `two_sum(nums, target)` that returns indices [i, j] (i<j) such that nums[i]+nums[j]=target. If none, return []. Prefer O(n) time, O(n) space. Handle negatives and duplicates.
```

**Generated Solution:**
```python
def two_sum(nums, target):
    lookup = {}
    for i, x in enumerate(nums):
        y = target - x
        if y in lookup:
            return [lookup[y], i]
        lookup[x] = i
    return []
```

**Test Results:**
```
....                                                                     [100%]
4 passed in 0.02s
```

## 🔧 Adding New Tasks

1. **Create task directory:**
   ```bash
   mkdir tasks/your_task
   ```

2. **Add specification:**
   ```bash
   echo "Your task description" > tasks/your_task/spec.md
   ```

3. **Create solution template:**
   ```bash
   mkdir tasks/your_task/src
   touch tasks/your_task/src/solution.py
   ```

4. **Add test cases:**
   ```bash
   mkdir tasks/your_task/tests
   # Add your test files
   ```

5. **Run the task:**
   ```bash
   python -m scripts.run_task --task your_task
   ```

## 📊 Output and Logging

### Run Artifacts
Each execution creates timestamped directories in `outputs/runs/`:

```
outputs/runs/task_name-YYYYMMDD-HHMMSS-attempt/
├── solution.py    # Generated code
└── trace.txt      # Test execution results
```

### State Tracking
The system maintains detailed state information:
- Attempt history with success/failure
- Error traces and debugging information
- Performance metrics and timing data

## 🛠️ Development

### Running Tests
```bash
# Test the two_sum task
python -m scripts.run_task --task two_sum

# Run with verbose output
python -m scripts.run_task --task two_sum --max-attempts 1
```

### Extending the System

**Adding New LLM Providers:**
```python
# In agent/llm.py
elif PROVIDER == "your_provider":
    # Your implementation
```

**Adding New Languages:**
```python
# In agent/sandbox.py
def run_tests_for_language(language, code):
    # Your implementation
```

**Custom Prompts:**
```bash
# Edit files in agent/prompts/
# planner.txt, coder.txt, critic.txt
```

## 🔒 Security Features

- **Isolated Execution**: Code runs in temporary directories
- **Automatic Cleanup**: Temporary files are removed after execution
- **Timeout Protection**: Prevents infinite loops and hanging processes
- **Input Validation**: Comprehensive validation of all inputs
- **Error Handling**: Graceful degradation on failures

## 📈 Performance

- **Efficiency**: Generates optimal O(n) solutions
- **Speed**: Fast execution with minimal overhead
- **Reliability**: Robust error handling and recovery
- **Scalability**: Easy to add new tasks and languages

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Inspired by the principles of agentic AI and self-correcting systems
- Built with modern Python practices and type safety
- Designed for extensibility and real-world applicability

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/self-correcting-agent/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/self-correcting-agent/discussions)
- **Documentation**: [Wiki](https://github.com/yourusername/self-correcting-agent/wiki)

---

**⭐ Star this repository if you find it helpful!**