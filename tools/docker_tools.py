import subprocess
from langchain_core.tools import tool

@tool
def show_running_containers():
    """Show running Docker containers"""
    result = subprocess.run(["docker", "ps"], capture_output=True, text=True)
    return result.stdout

@tool
def show_container_logs(container_name: str):
    """Get logs of container"""
    result = subprocess.run(
        ["docker", "logs", "--tail", "20", container_name],
        capture_output=True,
        text=True
    )
    return result.stdout