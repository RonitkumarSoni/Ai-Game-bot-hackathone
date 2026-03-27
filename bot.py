import os
from typing import List
from composio import App, ComposioToolSet
from anthropic import Anthropic
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Composio Toolset with the API Key
toolset = ComposioToolSet(api_key=os.getenv("COMPOSIO_API_KEY"))



# Create a list of skills (tools) you want to use
# Refer to the 'skills/' directory for available skills
tools = toolset.get_tools(apps=[App.GITHUB, App.SLACK, App.GMAIL])

# Initialize Anthropic Claude
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def run_bot(prompt: str):
    print(f"User Tool Request: {prompt}")
    
    # This is a placeholder for a full agent loop.
    # In a real bot, you would use a framework like LangGraph, CrewAI, or simple tool-calling loops.
    # Here we just show how to call the toolset.
    
    response = client.messages.create(
        model="claude-3-5-sonnet-20240620",
        max_tokens=1024,
        tools=tools,
        messages=[{"role": "user", "content": prompt}]
    )
    
    print("Bot Response:", response)

if __name__ == "__main__":
    print("AI Game Bot Initialized with Composio Skills!")
    # Example usage:
    # run_bot("Check my latest GitHub notifications")
