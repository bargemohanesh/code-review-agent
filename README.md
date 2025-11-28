\# AI-Powered Code Review Agent



A multi-agent system that automates code review using local LLMs (Qwen 2.5) to analyze security vulnerabilities, code quality issues, and generate comprehensive review reports.



\## Problem Statement



Manual code reviews are:

\- Time-consuming (4-8 hours/week per developer)

\- Inconsistent across reviewers

\- Prone to missing security vulnerabilities

\- Bottleneck in development cycles



\## Solution



AI-Powered Code Review Agent - A sequential multi-agent system that:

\- Automatically analyzes git pull requests

\- Detects security vulnerabilities (SQL injection, XSS, hardcoded secrets)

\- Identifies code quality issues (error handling, complexity, best practices)

\- Generates actionable review reports

\- Maintains review history with session memory



\## Architecture

```

+-----------------------------------------------------+

|           Code Review Orchestrator                  |

+-----------------------------------------------------+

&nbsp;                       |

&nbsp;       +---------------+---------------+

&nbsp;       |               |               |

&nbsp;       v               v               v

+-------------+  +-------------+  +-------------+

| Code Parser |->|  Security   |->|   Quality   |

|    Agent    |  |    Agent    |  |    Agent    |

+-------------+  +-------------+  +-------------+

&nbsp;                       |

&nbsp;                       v

&nbsp;               +-------------+

&nbsp;               |   Report    |

&nbsp;               |  Generator  |

&nbsp;               +-------------+

```



\### Agent Flow (Sequential)

1\. Code Parser Agent: Extracts git diff and analyzes changes

2\. Security Agent: Scans for vulnerabilities (SQL injection, XSS, secrets)

3\. Quality Agent: Checks best practices and code quality

4\. Report Generator Agent: Creates final review report



\## Features



\- Multi-Agent System: 4 sequential agents working together

\- Local LLM: Uses Qwen 2.5 7B via Ollama (no API costs)

\- Security Analysis: Detects SQL injection, XSS, hardcoded credentials

\- Quality Analysis: Identifies code smells, missing error handling

\- Session Memory: Tracks review history across runs

\- Observability: Detailed logging with execution metrics

\- Custom Tools: Git integration for diff parsing



\## Requirements



\- Python 3.10+

\- Ollama (local LLM runtime)

\- Git

\- 8GB+ RAM (16GB recommended)



\## Installation



\### 1. Install Ollama

Download from: https://ollama.com/download

```bash

\# Pull Qwen model

ollama pull qwen2.5:7b-instruct

```



\### 2. Clone \& Setup

```bash

git clone <your-repo-url>

cd code-review-agent



\# Create virtual environment

python -m venv venv

venv\\Scripts\\activate  # Windows

\# source venv/bin/activate  # Linux/Mac



\# Install dependencies

pip install -r requirements.txt

```



\### 3. Verify Setup

```bash

python test\_parser.py

```



\## Usage



\### Review Code Changes

```bash

python main.py <path\_to\_git\_repo>

```



\### View Review History

```bash

python main.py --history

```



\### Example Output

```

============================================================

CODE REVIEW REPORT

Generated: 2025-11-28 17:30:23

============================================================

Overall Assessment: Needs Changes



Key Concerns:

1\. SQL Injection Risk in get\_user function

2\. XSS Vulnerability in display\_message

3\. Missing Error Handling



Recommendations:

1\. Use parameterized queries

2\. Sanitize user input before HTML rendering

3\. Add comprehensive error handling

============================================================

```



\## Performance Metrics



\- Total Review Time: approximately 13 seconds

\- Code Parser: 0.04s

\- Security Analysis: 3.06s

\- Quality Analysis: 3.91s

\- Report Generation: 3.29s



\## Kaggle Capstone Requirements Met



REQUIREMENT 1: Multi-agent system - 4 sequential agents

REQUIREMENT 2: Custom tools - Git diff parser

REQUIREMENT 3: Sessions \& Memory - Review history tracking

REQUIREMENT 4: Observability - Logging with execution metrics

REQUIREMENT 5: Local LLM - Qwen 2.5 via Ollama



\## Project Structure

```

code-review-agent/

├── agents/

│   ├── code\_parser.py       # Parses git diffs

│   ├── security\_agent.py    # Security analysis

│   ├── quality\_agent.py     # Code quality checks

│   └── report\_generator.py  # Final report

├── utils/

│   ├── session\_manager.py   # Memory management

│   └── logger.py            # Observability

├── main.py                  # Orchestrator

├── config.py                # Configuration

├── requirements.txt

└── README.md

```



\## Configuration



Edit config.py:

```python

OLLAMA\_BASE\_URL = "http://localhost:11434"

MODEL\_NAME = "qwen2.5:7b-instruct"

TEMPERATURE = 0.1

```



\## Business Impact



\- 60-70% reduction in manual review time

\- Consistent quality standards

\- Early detection of security vulnerabilities

\- Improved code quality across team



\## Limitations



\- Requires git repository with commits

\- Works with uncommitted changes (diff from HEAD)

\- Local LLM requires decent hardware



\## Future Enhancements



\- GitHub/GitLab API integration

\- Multi-language support

\- Custom rule configuration

\- CI/CD pipeline integration

\- Web dashboard



\## License



MIT License



\## Author



Mohanesh - AI/ML Engineer

LinkedIn: \[Your LinkedIn URL]

GitHub: \[Your GitHub URL]



---



Built for Kaggle Agents Intensive Capstone Project 2025

