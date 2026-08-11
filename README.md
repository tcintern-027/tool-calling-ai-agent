# Task 9 — AI Tool-Using Agent

An AI assistant built with **LangChain, LangGraph, Groq, OpenWeather, and LangSmith** that can reason about user requests, select appropriate external tools, execute them, and use their results to generate responses.

The project demonstrates the core architecture of an AI agent: an LLM is not limited to generating text, but can interact with external systems through tools.

## Features

* LLM-powered AI assistant
* LangGraph-based agent workflow
* LangChain tool calling
* Calculator tool
* Real-time weather data through OpenWeather API
* Automatic tool selection
* Multi-step tool execution
* External API error handling
* LangSmith tracing and observability
* Environment-based configuration
* Interactive CLI interface

## Tech Stack

* **Python**
* **LangChain**
* **LangGraph**
* **Groq**
* **OpenWeather API**
* **LangSmith**
* **Requests**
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

## Architecture

The assistant uses a LangGraph workflow to control the agent loop.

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
                         ┌─────────┐
                         │ Groq LLM│
                         └────┬────┘
                              │
                 ┌────────────┴────────────┐
                 │                         │
          Tool required              No tool required
                 │                         │
                 ▼                         ▼
          ┌─────────────┐             Final Response
          │ Tool Router │
          └──────┬──────┘
                 │
          ┌──────┴──────────┐
          │                 │
          ▼                 ▼
     Calculator          Weather
                            │
                            ▼
                     OpenWeather API
                            │
                            ▼
                       Tool Result
                            │
                            ▼
                         Groq LLM
                            │
                            ▼
                      Final Response
```

The agent follows the general loop:

```text
Reason → Decide → Act → Observe → Respond
```

When the LLM determines that an external tool is necessary, LangGraph routes the request to the appropriate tool. The tool result is then added back to the message state and passed to the LLM for the final response.

## Tools

### Calculator

The calculator tool handles mathematical operations.

Example:

```text
What is 875 * 46?
```

The agent can also perform multi-step calculations:

```text
What is 876 * 23 and then add 555?
```

The LLM can determine that the calculation requires a tool and execute the required operation before producing the final answer.

### Weather

The weather tool retrieves current weather information through the **OpenWeather Current Weather API**.

It provides information including:

* Temperature
* Feels-like temperature
* Humidity
* Weather conditions
* Wind speed
* Wind direction
* Atmospheric pressure
* Visibility

Example:

```text
What is the current weather in Lahore?
```

The weather request flows through:

```text
User
 ↓
LangGraph Agent
 ↓
Groq
 ↓
Weather Tool
 ↓
OpenWeather API
 ↓
Weather Result
 ↓
Groq
 ↓
Final Response
```

The OpenWeather API key is stored in the `.env` file and is excluded from version control.

## LangGraph Workflow

The agent workflow is implemented using `StateGraph` and `ToolNode`.

```text
START
  │
  ▼
Agent
  │
  ├────────────── No tool call ──────────────► END
  │
  ▼
Tools
  │
  ▼
Agent
  │
  ▼
END
```

The agent state maintains the conversation messages using LangGraph's message reducer.

When the model returns a tool call, the workflow routes execution to the `ToolNode`. After the tool executes, control returns to the agent so the LLM can interpret the tool result.

## LangSmith

LangSmith is integrated for tracing and observability of the agent workflow.

Tracing allows the execution of the system to be inspected, including:

* LLM calls
* Agent execution
* Tool calls
* Tool results
* Workflow execution
* Latency
* Errors

The project uses a dedicated LangSmith project:

```env
LANGSMITH_PROJECT=task-9-ai-agents
```

This makes it possible to inspect how the agent decides which tools to use and how the workflow executes.

## Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here

LANGSMITH_TRACING=true
LANGSMITH_API_KEY=your_langsmith_api_key_here
LANGSMITH_PROJECT=task-9-ai-agents

OPENWEATHER_API_KEY=your_openweather_api_key_here
```

Never commit the `.env` file.

The repository includes `.env.example` containing placeholder values.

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

Activate the environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

## Running the Application

Start the assistant from the project root:

```powershell
python -m app.main
```

The application provides an interactive CLI:

```text
============================================================
AI TOOL-USING ASSISTANT
============================================================
Type 'exit' to quit.

You: What is 875 * 46?

Assistant: The result of 875 * 46 is 40250.
```

Type:

```text
exit
```

to close the application.

## Testing the Weather Tool

The weather tool can also be tested independently.

### Lahore

```powershell
python -c "from app.tools.weather import get_weather; print(get_weather.invoke({'city': 'Lahore'}))"
```

### Islamabad

```powershell
python -c "from app.tools.weather import get_weather; print(get_weather.invoke({'city': 'Islamabad'}))"
```

Testing the tool independently makes it easier to distinguish between API issues and agent/workflow issues.

## Error Handling

The weather tool handles common external API failures, including:

* Invalid API keys
* Inactive API keys
* City not found
* Request timeouts
* Connection failures
* HTTP request errors
* Invalid API responses

Instead of allowing an external API failure to crash the application, the tool returns a controlled error message that can be handled by the agent.

## Example Interactions

### Mathematical Query

```text
You: What is 875 * 46?

Assistant: The result of 875 * 46 is 40250.
```

### Weather Query

```text
You: What is the current weather in Lahore?

Assistant: Current weather in Lahore, Pakistan: ...
```

### Multi-Step Calculation

```text
You: What is 876 * 23 and then add 555?

Assistant: The answer to 876 * 23 is 20148.
Then, adding 555 to that result gives 20703.
```

### General Question

```text
You: What is an AI agent?

Assistant: An AI agent is a system that can reason about a
task, select tools, perform actions, and use the results
to generate an appropriate response.
```

For general questions that do not require external tools, the LLM can respond directly without invoking a tool.

## Core Concepts Demonstrated

This project demonstrates how modern AI agents combine:

* Large Language Models
* Tool Calling
* Function Calling
* External APIs
* LangGraph State Machines
* Tool Execution
* Multi-step Reasoning
* Error Handling
* Observability
* Agent Workflows

The key distinction between a normal LLM call and an agent is that the agent can determine when it needs to interact with external tools and incorporate the resulting information into its response.

## Project Goal

The purpose of this project is to build a practical foundation for AI agent development using the LangChain and LangGraph ecosystem.

Instead of simply asking an LLM for an answer, the system allows the model to:

1. Understand the user's request.
2. Determine whether a tool is necessary.
3. Select an appropriate tool.
4. Execute the tool.
5. Receive the tool result.
6. Incorporate the result into the conversation.
7. Generate the final response.
