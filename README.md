# AI Tool-Using Assistant

A multi-step AI agent built with **LangGraph, LangChain, Groq, and Python**. The agent can reason about a user's request, select the appropriate tool, execute it, pass the result back through the workflow, and continue until a final response can be produced.

## Features

- LangGraph-based agent workflow
- Typed agent state with message history
- Conditional routing between agent and tool execution
- Multiple tool support
- Calculator tool for mathematical expressions
- Real-time weather tool powered by the OpenWeather API
- Multi-step tool workflows
- Tool results passed back into the agent state
- Graceful handling of calculator and weather API errors
- Location disambiguation for supported Pakistani cities
- System prompt for controlled tool usage and fictional-location handling
- LangSmith tracing and monitoring
- CLI-based interaction

## Tech Stack

- Python
- LangChain
- LangGraph
- Groq
- Llama 3.3 70B Versatile
- OpenWeather API
- LangSmith
- Requests
- python-dotenv

## Project Structure

```text
Task 9 AI Agents/
│
├── app/
│   ├── __init__.py
│   ├── agent.py
│   ├── config.py
│   ├── main.py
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
Agent Workflow

The agent follows a cyclic LangGraph workflow:

User Request
     │
     ▼
┌─────────────┐
│    Agent    │
│ Analyze     │
│ Request     │
└──────┬──────┘
       │
       ▼
  Tool Required?
    /       \
  Yes        No
   │          │
   ▼          ▼
┌─────────┐  Final
│  Tools  │ Response
│ Execute │
└────┬────┘
     │
     ▼
 Update State
     │
     ▼
   Agent
     │
     └──────► Continue until final response

The workflow consists of:

State — stores conversation messages and tool results.
Agent Node — sends the current state to the LLM.
Tool Node — executes tools selected by the agent.
Conditional Routing — determines whether another tool execution is required or the workflow should finish.
State Updates — tool results are added back to the graph state before the next agent step.
Available Tools
Calculator

The calculator tool handles arithmetic expressions such as:

875 * 46

It validates expressions before evaluation and handles errors such as division by zero and excessively long expressions.

Example:

You: What is 875 * 46?

Assistant: The result of 875 * 46 is 40250.
Weather

The weather tool retrieves current weather information using the OpenWeather API.

It provides:

Temperature
Feels-like temperature
Weather condition
Humidity
Wind speed
Wind direction
Atmospheric pressure
Visibility
Resolved location and coordinates

Example:

You: What is the current weather in Lahore?

Assistant: The current weather in Lahore is 32.4°C with a clear sky.
It feels like 39.4°C due to humidity. The humidity is 66%,
wind speed is 2.7 m/s, and wind direction is 101°.
The atmospheric pressure is 1001 hPa, and visibility is 10.0 km.

The weather tool also disambiguates supported Pakistani cities by explicitly resolving them within Pakistan.

Multi-Step Tool Usage

The agent can use multiple tools sequentially when a request requires it.

For example:

You: What is the current temperature in Lahore in Fahrenheit?

The agent performs:

Agent
  ↓
Weather Tool
  ↓
Current Lahore temperature: 32.4°C
  ↓
Agent
  ↓
Calculator
  ↓
32.4°C → 90.32°F
  ↓
Agent
  ↓
Final Response

This demonstrates LangGraph's ability to coordinate multiple tool calls and pass intermediate results through the workflow.

Handling Invalid or Fictional Locations

The agent is instructed not to fabricate weather information for fictional locations.

For example:

You: What is the weather in Zootopia?

Assistant: Zootopia is a fictional city and does not exist in the real world.
As a result, I cannot provide the current weather for this location.

This prevents the agent from treating an arbitrary location returned by a geocoding/weather service as necessarily valid in the user's intended context.

Error Handling

The tools include defensive error handling.

Calculator

Handles:

Invalid characters
Division by zero
Invalid mathematical expressions
Excessively long expressions
Other evaluation errors

Example:

You: Calculate 10 / 0

Assistant: The expression 10 / 0 is undefined in mathematics because
division by zero is not allowed.
Weather

Handles:

Missing API key
Invalid API key
API activation issues
City not found
Request timeout
Connection failures
API request failures
Invalid API responses
Environment Variables

Create a .env file in the project root:

GROQ_API_KEY=your_groq_api_key
OPENWEATHER_API_KEY=your_openweather_api_key

LANGSMITH_TRACING=true
LANGSMITH_API_KEY=your_langsmith_api_key
LANGSMITH_PROJECT=task-9-ai-agents

Never commit .env or API keys to GitHub.

The repository includes .env.example for configuring the required environment variables.

Installation

Clone the repository and navigate into the project:

cd "C:\Internship Tasks\Task 9 AI Agents"

Create and activate a virtual environment if required:

python -m venv venv
.\venv\Scripts\Activate.ps1

Install dependencies:

pip install -r requirements.txt
Running the Application

From the project root:

python -m app.main

The application starts an interactive CLI:

============================================================
AI TOOL-USING ASSISTANT
============================================================
Type 'exit' to quit.

You:

Enter requests and type exit to terminate the application.

Example Requests
Calculator
What is 875 * 46?
Weather
What is the current weather in Lahore?
Multi-Step Workflow
What is the current temperature in Islamabad in Fahrenheit?
Error Handling
Calculate 10 / 0
Fictional Location Handling
What is the weather in Zootopia?
LangSmith

LangSmith tracing is integrated into the project to monitor agent execution.

A request involving multiple tools can be inspected as a workflow containing:

Agent
  ↓
Weather Tool
  ↓
Agent
  ↓
Calculator
  ↓
Agent
  ↓
Final Response

This makes it possible to inspect tool calls, intermediate results, execution flow, and model behavior.

Assignment Coverage

This project demonstrates the core concepts of the LangGraph agent workflow:

LangGraph State
Nodes and Edges
Tool Nodes
Conditional Routing
Multi-Step Agent Workflows
Handling Tool Results
Multiple Tool Usage
Error Handling
LangSmith Tracing
Security

API keys are loaded from environment variables and should never be hard-coded into the source code.

Make sure .env remains excluded from version control:

.env
License

This project was developed for educational and internship purposes.