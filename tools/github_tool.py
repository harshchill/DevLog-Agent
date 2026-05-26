import os
from github import Github
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

def get_github_repo():
    client = Github(os.getenv("GITHUB_TOKEN"))
    repo = client.get_repo(os.getenv("GITHUB_REPO"))

    return repo

def update_devlog(summary : str) -> str:
    repo = get_github_repo()

    file = repo.get_contents("devlog.md")

    current_content = file.decoded_content.decode("utf-8")

    today = datetime.now().strftime("%d %B %Y")
    new_entry = f"##{today}\n{summary}\n\n"

    new_content = current_content.replace(
        "# Dev Log\n",
        f"# Dev Log\n\n{new_entry}"
    )

    repo.update_file(
        path="devlog.md",
        message=f" # Dev Log {today}",
        sha=file.sha,
        content=new_content
    )

    return f"devlog.md updated for {today}"

if __name__ == "__main__":
    result = update_devlog("Test entry - making sure GitHub tool works")
    print(result)