# Orderflux AI

Orderflux AI is an intelligent orchestration framework built with LangChain and OpenAI, designed to manage complex workflows and prompt-driven logic.

## Overview

Orderflux AI leverages advanced LLM capabilities to automate and streamline processes through structured human and system prompts. The project is designed for extensibility, with a clear separation between core logic, configuration, and prompt management.

## Features

- **Prompt Orchestration**: Dedicated management for human and system prompts.
- **LangChain Integration**: Built on top of the LangChain ecosystem for robust LLM workflows.
- **Modular Architecture**: Clean separation of concerns with `src/` for core logic and `experiments/` for research.
- **Configurable Environment**: Easy setup via `.env` and centralized settings.

## Project Structure

```text
orderflux-ai/
├── main.py              # Application entry point
├── src/                 # Core application logic
│   ├── config/          # Configuration management
│   ├── prompts/         # Prompt templates (human & system)
│   ├── settings.py      # Project settings and paths
│   └── utils/           # Utility functions
├── experiments/         # Local testing and experimentation
├── notebooks/           # Jupyter notebooks for research
├── pyproject.toml       # Dependency and project configuration
└── README.md            # Project documentation
```

## Getting Started

### Prerequisites

- Python 3.13+
- An OpenAI API Key

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/orderflux-ai.git
   cd orderflux-ai
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Configuration

Create a `.env` file in the root directory and add your OpenAI API key:

```env
OPENAI_API_KEY=your_api_key_here
```

### Usage

To run the main application:

```bash
python main.py
```

For running experiments:

```bash
python experiments/local_run.py
```

## Technologies Used

- [Python](https://www.python.org/)
- [LangChain](https://python.langchain.com/)
- [OpenAI](https://openai.com/)
- [Jupyter Notebooks](https://jupyter.org/)