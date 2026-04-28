from fastapi import FastAPI
from config import get_llm
import subprocess

app = FastAPI()

# ----------------------------
# Run command
# ----------------------------
def run(cmd):
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout if result.stdout else result.stderr


# ----------------------------
# Get pods
# ----------------------------
def get_pods():
    return run(["kubectl", "get", "pods"])

# ----------------------------
# Detect failing pods
# ----------------------------
def get_failing_pods(pods_output):
    failing = []

    for line in pods_output.splitlines()[1:]:
        if any(x in line for x in ["CrashLoopBackOff", "Error", "Pending"]):
            failing.append(line.split()[0])

    return failing


# ----------------------------
# Logs
# ----------------------------
def get_logs(pod):
    return run(["kubectl", "logs", pod, "--previous"])


# ----------------------------
# Describe
# ----------------------------
def get_describe(pod):
    return run(["kubectl", "describe", "pod", pod])


# ----------------------------
# AI report
# ----------------------------
def generate_report(pods, details):
    llm = get_llm()

    prompt = f"""
You are an AIOps system.

Cluster Pods:
{pods}

Failing Pod Details:
{details}

Give:
1. Issues detected
2. Root cause
3. Fix steps
4. Commands

Be clear and structured.
"""

    response = llm.invoke(prompt)
    return response.content


# ----------------------------
# API Endpoint
# ----------------------------
@app.get("/analyze")
def analyze():
    pods = get_pods()
    failing_pods = get_failing_pods(pods)

    if not failing_pods:
        return {
            "status": "healthy",
            "message": "No issues detected"
        }

    details = ""

    for pod in failing_pods:
        logs = get_logs(pod)
        describe = get_describe(pod)

        details += f"\n=== {pod} ===\n"
        details += f"Logs:\n{logs}\n"
        details += f"Describe:\n{describe}\n"

    report = generate_report(pods, details)

    return {
        "status": "issue_detected",
        "failing_pods": failing_pods,
        "report": report
    }