# AI Tool-Using Assistant

A multi-step AI agent built with **Python, LangChain, LangGraph, and Groq**. The agent can intelligently select and execute tools, maintain conversation context, and coordinate multiple tool calls through a structured LangGraph workflow.

## Features

- LangGraph-based agent workflow
- Conversation memory using LangGraph state and checkpoints
- Multiple conversation sessions using unique thread IDs
- `/new` command to start a new conversation
- `/reset` command to clear the current conversation
- Calculator tool for mathematical expressions
- Real-time weather tool using the OpenWeather API
- Multi-step tool execution
- Context-aware follow-up questions
- Graceful handling of tool/API errors
- LangSmith tracing and monitoring

## Tech Stack

- **Python**
- **LangChain**
- **LangGraph**
- **Groq / Llama 3.3 70B**
- **OpenWeather API**
- **LangSmith**
- **Requests**
- **python-dotenv**

## Project Structure

```text
Task 9 AI Agents/
│
├── app/
│   ├── agent.py
│   ├── config.py
│   ├── main.py
│   │
│   ├── graph/
│   │   └── workflow.py
│   │
│   └── tools/
│       ├── calculator.py
│       └── weather.py
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## LangGraph Workflow

The agent uses a cyclic LangGraph workflow:

```text
User Input
    ↓
Agent
    ↓
Tool Required?
   ↙       ↘
 Yes        No
  ↓          ↓
Tools     Final Answer
  ↓
Update State
  ↓
Agent
```

The graph stores conversation messages in its state, allowing the agent to use previous messages when handling follow-up questions.

## Tools

### Calculator

Evaluates mathematical expressions and validates input before execution.

### Weather

Retrieves current weather information from OpenWeather, including:

- Temperature
- Feels-like temperature
- Weather conditions
- Humidity
- Wind speed and direction
- Atmospheric pressure
- Visibility
- Resolved location and coordinates

The weather tool also handles invalid locations, API errors, connection errors, and timeouts.

## Conversation Memory

Each conversation receives a unique `thread_id`.

Example:

```text
My name is Zarwan.
→ What is my name?
→ Your name is Zarwan.
```

Starting a new conversation creates a separate thread:

```text
/new
```

The current conversation can be cleared with:

```text
/reset
```

This keeps different conversations isolated while allowing the agent to maintain context across multiple turns and tool calls.

## Setup

Clone the repository and enter the project directory:

```powershell
git clone <repository-url>
cd "Task 9 AI Agents"
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Create the environment file:

```powershell
Copy-Item .env.example .env
```

Add the required API keys to `.env`:

```env
GROQ_API_KEY=your_groq_api_key
OPENWEATHER_API_KEY=your_openweather_api_key

LANGSMITH_TRACING=true
LANGSMITH_API_KEY=your_langsmith_api_key
LANGSMITH_PROJECT=task-9-ai-agents
```

Run the assistant:

```powershell
python -m app.main
```

## Example

```text
You: What is the current weather in Lahore?

[TOOLS] Executing selected tool(s)...
[TOOLS] Result: Current weather information...

Assistant: The current weather in Lahore is ...

You: What about in Fahrenheit?

[TOOLS] Executing selected tool(s)...
[TOOLS] Result: 91.4

Assistant: The current temperature in Lahore is 91.4°F.
```

## Commands

```text
/new     Start a new conversation
/reset   Reset the current conversation
exit     Exit the application
```

## Purpose

This project demonstrates how **LangGraph manages state, conversation memory, conditional routing, tool execution, and multi-step agent workflows** while integrating external APIs and LangSmith observability.