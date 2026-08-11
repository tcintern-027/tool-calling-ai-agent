# Task 9 — AI Tool-Using Agent

A simple AI agent built with **LangChain, LangGraph, and Groq** that can decide when to use external tools to answer user requests.

This project is part of the AI Agents learning series and focuses on understanding how LLMs interact with external tools and how LangGraph can be used to build agentic workflows.

## Features

* LLM-powered AI assistant
* Tool calling with LangChain
* Agent workflow implemented using LangGraph
* Calculator tool for mathematical operations
* Weather tool for weather-related requests
* Automatic tool selection by the LLM
* Multi-step tool usage
* Direct responses when no tool is required
* Environment variable configuration for API keys
* Foundation for LangSmith observability and evaluation

## Tech Stack

* **Python**
* **LangChain**
* **LangGraph**
* **Groq**
* **Pydantic**
* **python-dotenv**

## Project Structure

```text
Task 9 AI Agents/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── agent.py
│   ├── config.py
│   │
│   ├── graph/
│   │   ├── __init__.py
│   │   └── workflow.py
│   │
│   └── tools/
│       ├── __init__.py
│       ├── calculator.py
│       └── weather.py
│
├── .env
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## How the Agent Works

The application follows an agentic workflow:

```text
User Request
     │
     ▼
┌─────────────┐
│  LangGraph  │
│    Agent    │
└──────┬──────┘
       │
       ▼
    Groq LLM
       │
       ├─────────────── No tool required ──────────────► Final Answer
       │
       ▼
   Tool Selection
       │
       ├──────────────► Calculator
       │
       └──────────────► Weather
                              │
                              ▼
                         Tool Result
                              │
                              ▼
                           Groq LLM
                              │
                              ▼
                         Final Answer
```

The LLM decides whether a tool is required. If a tool is selected, LangGraph routes execution to the appropriate `ToolNode`. The tool result is then returned to the LLM, which generates the final response.

## Available Tools

### Calculator

Used for mathematical operations such as:

```text
What is 875 * 46?
```

The agent can also perform multi-step calculations:

```text
What is 876 * 23 and then add 555?
```

### Weather

Used for weather-related requests such as:

```text
What is the weather like in Lahore?
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd "Task 9 AI Agents"
```

Create a virtual environment:

```powershell
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
LANGSMITH_TRACING=true
LANGSMITH_API_KEY=your_langsmith_api_key
LANGSMITH_PROJECT=task-9-ai-agents
```

Never commit the `.env` file to GitHub.

## Running the Application

From the project root:

```powershell
python -m app.main
```

The application starts an interactive CLI:

```text
============================================================
AI TOOL-USING ASSISTANT
============================================================
Type 'exit' to quit.

You: What is 875 * 46?

Assistant: The result of 875 * 46 is 40250.
```

Exit the application with:

```text
exit
```

## Learning Objectives

This project demonstrates the fundamental concepts behind AI agents:

1. Tool Calling
2. Function Calling
3. Tool Definition
4. LLM Tool Selection
5. Passing Tool Results Back to the LLM
6. Agentic Workflows
7. LangGraph State Management
8. Multi-step Tool Usage
9. Error Handling
10. Observability and Evaluation

## Roadmap

The project will be expanded in the following stages:

* [x] Basic LangGraph agent
* [x] Groq LLM integration
* [x] Calculator tool
* [x] Weather tool
* [x] Tool calling
* [x] Multi-step tool usage
* [ ] Tool selection logging
* [ ] Improved tool error handling
* [ ] LangSmith tracing
* [ ] LangSmith evaluation
* [ ] RAG knowledge-base tool
* [ ] FastAPI backend
* [ ] React + Tailwind frontend
* [ ] Production deployment

## Challenge Requirements

The current implementation satisfies the core challenge requirements:

| Requirement                       | Status |
| --------------------------------- | ------ |
| Accept a user request             | ✅      |
| Decide whether a tool is required | ✅      |
| Use at least two tools            | ✅      |
| Calculator tool                   | ✅      |
| Weather tool                      | ✅      |
| Call the appropriate tool         | ✅      |
| Pass tool results back to the LLM | ✅      |
| Generate a final response         | ✅      |
| LangGraph workflow                | ✅      |
| Tool selection logging            | ⏳      |
| LangSmith evaluation              | ⏳      |
| Tool error handling               | ⏳      |

## License

This project is created for educational and portfolio purposes.
