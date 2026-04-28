from config import get_llm
import subprocess
import time


# ----------------------------
# Utility to run shell commands
# ----------------------------
def run(cmd):
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout if result.stdout else result.stderr


# ----------------------------
# Get all pods
# ----------------------------
def get_pods():
    return run(["kubectl", "get", "pods"])


# ----------------------------
# Detect failing pods (NO duplicate call now)
# ----------------------------
def get_failing_pods(pods_output):
    failing = []

    for line in pods_output.splitlines()[1:]:
        if any(x in line for x in ["CrashLoopBackOff", "Error", "Pending"]):
            pod_name = line.split()[0]
            failing.append(pod_name)

    return failing


# ----------------------------
# Get logs (use --previous for crash cases)
# ----------------------------
def get_logs(pod):
    return run(["kubectl", "logs", pod, "--previous"])


# ----------------------------
# Get pod details
# ----------------------------
def get_describe(pod):
    return run(["kubectl", "describe", "pod", pod])


# ----------------------------
# Generate AI report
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
# Main monitoring loop
# ----------------------------
def monitor():
    while True:
        pods = get_pods()
        failing_pods = get_failing_pods(pods)

        if failing_pods:
            print("\n🚨 Issue detected!\n")

            details = ""

            for pod in failing_pods:
                logs = get_logs(pod)
                describe = get_describe(pod)

                details += f"\n=== {pod} ===\n"
                details += f"Logs:\n{logs}\n"
                details += f"Describe:\n{describe}\n"

            report = generate_report(pods, details)

            print("\n=== AIOps Report ===\n")
            print(report)

        else:
            print("✅ All good...")

        time.sleep(20)  # check every 20 seconds


# ----------------------------
# Entry point
# ----------------------------
if __name__ == "__main__":
    monitor()