# AI DevOps Assistant

AI DevOps Assistant is a beginner-friendly Python project built on Azure OpenAI for DevOps troubleshooting. It can inspect Docker containers, check Kubernetes pods, collect logs, and ask an LLM to explain the issue in simple words with suggested fix steps.

This project is useful as a learning demo because it shows how to connect:

- Python
- FastAPI
- LangChain tools
- Docker commands
- Kubernetes commands
- Azure OpenAI

This means the AI part of the project runs through Azure-hosted OpenAI models, while the application logic is written in Python.

## What This Project Does

This project has three main ways to work:

1. **Chat-style DevOps agent**
   You can ask questions in the terminal, and the agent can use Docker and Kubernetes tools to help troubleshoot problems.

2. **AIOps monitoring script**
   It keeps checking Kubernetes pods. If it finds failing pods like `CrashLoopBackOff`, `Error`, or `Pending`, it collects logs and descriptions, then asks the AI model to create a report.

3. **FastAPI service**
   It exposes an API endpoint that analyzes the current Kubernetes cluster state and returns a structured AI report.

## Simple Project Flow

1. The code runs Docker or Kubernetes commands.
2. It collects the raw output such as pod lists, logs, or container details.
3. That output is sent to an AI model.
4. The AI model explains:
   - what is wrong
   - possible root cause
   - suggested fix steps
   - useful commands to run next

## Project Structure

```text
ai-devops-assistant/
├── agent.py
├── aiops.py
├── api.py
├── config.py
├── Dockerfile
├── main.py
├── prompts.py
└── tools/
    ├── docker_tools.py
    └── k8s_tools.py
```

## File-by-File Explanation

### `main.py`
Starts a simple command-line chat loop.

- Loads the agent from `agent.py`
- Takes user input
- Sends the message to the agent
- Prints the AI response

Use this if you want an interactive terminal assistant.

### `agent.py`
Builds the AI agent.

- Loads the LLM from `config.py`
- Loads the system prompt from `prompts.py`
- Connects DevOps tools from `tools/docker_tools.py` and `tools/k8s_tools.py`

This file is the main brain wiring for the assistant.

### `aiops.py`
Runs a continuous Kubernetes monitoring loop.

- Gets all pods using `kubectl get pods`
- Detects failing pods
- Fetches logs and pod descriptions
- Sends the details to the LLM
- Prints an AI-generated incident report

Use this if you want automatic cluster health monitoring.

### `api.py`
Creates a FastAPI app with one main endpoint:

- `GET /analyze`

When called, it:

- checks Kubernetes pods
- finds failing pods
- collects logs and descriptions
- generates an AI report
- returns the result as JSON

Use this if you want to integrate the project with another UI or service.

### `config.py`
Creates the Azure OpenAI client.

This is where the LLM connection is configured.

### `prompts.py`
Stores the system prompt used by the agent.

It tells the AI to behave like a DevOps expert and give short, practical answers.

### `tools/docker_tools.py`
Contains LangChain tools for Docker:

- show running containers
- show logs for a specific container

### `tools/k8s_tools.py`
Contains LangChain tools for Kubernetes:

- get pods
- get pod logs
- describe a pod

## Main Features

- AI-powered DevOps troubleshooting
- Docker container inspection
- Kubernetes pod inspection
- Pod log analysis
- Pod description analysis
- Terminal-based chatbot experience
- API-based analysis through FastAPI
- Continuous monitoring mode for AIOps learning

## Technologies Used

- Python
- FastAPI
- Uvicorn
- LangChain
- LangChain OpenAI
- Azure OpenAI
- Docker CLI
- Kubernetes CLI (`kubectl`)

## Prerequisites

Before running this project, make sure you have:

- Python 3.11 or later
- `pip`
- Docker installed and running
- `kubectl` installed and connected to a cluster
- Access to an Azure OpenAI deployment

## Installation

### 1. Clone the project

```bash
git clone <your-repository-url>
cd ai-devops-assistant
```

### 2. Create a virtual environment

#### Windows PowerShell

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

#### Linux / WSL

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn langchain langchain-openai
```

## Configuration

The current code connects to Azure OpenAI through `config.py`.

The GitHub-safe version of this project reads Azure settings from environment variables instead of storing secrets in code.

Recommended environment variables:

```env
AZURE_OPENAI_API_KEY=your_key_here
AZURE_OPENAI_ENDPOINT=your_endpoint_here
AZURE_OPENAI_DEPLOYMENT=gpt-4.1-mini
AZURE_OPENAI_API_VERSION=2024-02-01
```

### Set environment variables

#### Windows PowerShell

```powershell
$env:AZURE_OPENAI_API_KEY="your_key_here"
$env:AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"
$env:AZURE_OPENAI_DEPLOYMENT="gpt-4.1-mini"
$env:AZURE_OPENAI_API_VERSION="2024-02-01"
```

#### Linux / WSL

```bash
export AZURE_OPENAI_API_KEY="your_key_here"
export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"
export AZURE_OPENAI_DEPLOYMENT="gpt-4.1-mini"
export AZURE_OPENAI_API_VERSION="2024-02-01"
```

## How to Run

### Option 1: Run the terminal chat assistant

```bash
python main.py
```

Example questions:

- `Show running Docker containers`
- `Get logs for my nginx container`
- `Check Kubernetes pods`
- `Describe pod my-app-pod`

### Option 2: Run the FastAPI service

```bash
uvicorn api:app --reload
```

Open:

- `http://127.0.0.1:8000/analyze`
- `http://127.0.0.1:8000/docs`

### Option 3: Run the AIOps monitoring script

```bash
python aiops.py
```

This script checks the cluster every 20 seconds and prints an AI report if it finds failing pods.

## API Response Example

If no issues are found:

```json
{
  "status": "healthy",
  "message": "No issues detected"
}
```

If issues are found:

```json
{
  "status": "issue_detected",
  "failing_pods": ["example-pod"],
  "report": "AI-generated root cause and fix steps"
}
```

## Docker Support

The project includes a `Dockerfile` intended to run the FastAPI app inside a container.

At the moment, that Dockerfile needs a small cleanup before it can be treated as a polished shareable setup, because its contents are duplicated.

Example build command:

```bash
docker build -t ai-devops-assistant .
```

Example run command:

```bash
docker run -p 8000:8000 ai-devops-assistant
```

If you want the container to access Kubernetes, you will also need:

- `kubectl` available inside the container
- cluster credentials mounted or configured correctly

## Use Cases

- Learning how AI agents can support DevOps work
- Demo project for interviews or college presentations
- Basic Kubernetes incident analysis
- Basic Docker troubleshooting assistant
- Starter project for building an internal AIOps tool

## Current Limitations

- It depends on command-line tools like Docker and `kubectl`
- It expects a working Kubernetes context
- Error handling is basic
- Authentication and secrets handling should be improved
- The current API has only one main endpoint
- The project is best suited for demos and learning, not production use yet

## Future Improvements

- Move secrets to environment variables
- Add proper logging and exception handling
- Add unit tests
- Add support for namespaces and multiple clusters
- Add Slack, Teams, or email alerts
- Add a web dashboard
- Add support for more DevOps tools like Helm, Prometheus, and Grafana

## Why This Project Is Good To Showcase

This project is good for showing because it demonstrates:

- AI + DevOps integration
- practical use of Docker and Kubernetes commands
- API development with FastAPI
- tool-based agent design using LangChain
- real troubleshooting flow instead of only chatbot text generation

In simple words, this project shows how AI can act like a junior DevOps helper that reads system output and explains what to do next.

## Important Note Before Sharing

Before showing this project publicly, make sure you do not commit any real API keys, `.env` files, or local virtual-environment files.

The current project is now safer to push because Azure credentials are expected from environment variables and `.gitignore` excludes common local files.

## Author Summary

AI DevOps Assistant is a simple but practical learning project that uses AI to inspect Docker containers and Kubernetes pods, detect issues, and suggest fixes. It is a strong beginner project for demonstrating how LLMs can be connected with real DevOps tools.