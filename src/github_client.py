"""
Day 049 - AI GitHub Issue Triager
src/github_client.py

Wraps PyGithub access patterns to fetch open issues, with fallback mock lists.
"""

import os
from github import Github
from dotenv import load_dotenv

load_dotenv()

class RepoClient:
    def __init__(self, repo_name: str):
        self.repo_name = repo_name
        self.token = os.getenv("GITHUB_TOKEN")
        self.github = Github(self.token) if self.token else None

    def fetch_unlabelled_issues(self) -> list:
        """Fetches issues lacking labels. Returns mock list if token is missing."""
        if not self.github:
            print("⚠️ GITHUB_TOKEN missing. Operating in Mock mode.")
            return [
                {
                    "number": 101,
                    "title": "Crash on file open",
                    "body": "When I try to import a large CSV file the application crashes. No error code displayed.",
                    "author": "user1"
                },
                {
                    "number": 102,
                    "title": "Support dark mode UI themes",
                    "body": "I would like to have a dark background option for accessibility purposes.",
                    "author": "user2"
                },
                {
                    "number": 103,
                    "title": "Broken link in documentation",
                    "body": "The link to settings.html on your readme points to a 404 page.",
                    "author": "bot-user[bot]" # Bot user check
                }
            ]
            
        try:
            repo = self.github.get_repo(self.repo_name)
            issues = []
            
            # Get open issues
            for issue in repo.get_issues(state="open"):
                # Skip if already labeled or last commenter is a bot
                if issue.labels:
                    continue
                    
                comments = list(issue.get_comments())
                if comments and "[bot]" in (comments[-1].user.login or ""):
                    continue
                    
                if "[bot]" in (issue.user.login or ""):
                    continue
                    
                issues.append({
                    "number": issue.number,
                    "title": issue.title,
                    "body": issue.body,
                    "author": issue.user.login,
                    "raw_issue": issue
                })
                
            return issues
        except Exception as e:
            print(f"⚠️ PyGithub error fetching issues: {e}")
            return []

    def apply_action(self, issue_dict: dict, label: str, comment: str = None):
        """Applies labels and comments to GitHub issues."""
        if not self.github:
            print(f"   [MOCK APPLY] Applied label '{label}' on Issue #{issue_dict['number']}")
            if comment:
                print(f"   [MOCK REPLY] Commented: \"{comment}\"")
            return
            
        try:
            raw_issue = issue_dict.get("raw_issue")
            if raw_issue:
                # Add label
                raw_issue.add_to_labels(label)
                # Add comment
                if comment:
                    raw_issue.create_comment(comment)
                print(f"✅ Executed triage updates on Issue #{issue_dict['number']}")
        except Exception as e:
            print(f"❌ Failed to apply action: {e}")
