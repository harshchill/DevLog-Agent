from tools.gmail import read_recent_gmails
from tools.github_tool import update_devlog
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain.messages import HumanMessage
import os
from dotenv import load_dotenv

load_dotenv()

@tool

def get_recent_emails()->str:
    """Reads email received in the last 24 hours from gmail and return as text."""
    return read_recent_gmails()

@tool
def update_github_repo(summary:str)->str:
    """Updates the devlog.md file in the github repo with today's email summary."""
    return update_devlog(summary)

llm = ChatGoogleGenerativeAI(
    model = "gemini-3.5-flash",
    google_api_key = os.getenv("GOOGLE_API_KEY")
)

tools = [get_recent_emails,update_github_repo]

agent = create_agent(llm ,tools=tools)

result = agent.invoke({
    "messages":HumanMessage(content=(
        "Read my emails from the last 24 hours. "
        "Summarize any work or important tasks. "
        "Then update my devlog.md on GitHub with a clean bullet point summary."
    ))
})

print(result["messages"][-1].content)