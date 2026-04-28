import subprocess
from langchain_core.tools import tool

def run_command(cmd):
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout if result.stdout else result.stderr


@tool
def get_pods():
    """Get all pods"""
    return run_command(["kubectl", "get", "pods"])


@tool
def get_pod_logs(pod_name: str):
    """Get logs of a pod"""
    return run_command(["kubectl", "logs", pod_name])


@tool
def describe_pod(pod_name: str):
    """Describe pod details"""
    return run_command(["kubectl", "describe", "pod", pod_name])