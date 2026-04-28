from langchain.agents import create_agent
from config import get_llm
from prompts import SYSTEM_PROMPT
from tools.docker_tools import show_running_containers, show_container_logs
from tools.k8s_tools import get_pods, get_pod_logs, describe_pod


def get_agent():
    llm = get_llm()
    tools = [show_running_containers, show_container_logs, get_pods, get_pod_logs, describe_pod]
    agent = create_agent(model=llm, tools=tools, system_prompt=SYSTEM_PROMPT)
    return agent
    
