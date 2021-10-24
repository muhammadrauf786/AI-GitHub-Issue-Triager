"""
Day 049 - AI GitHub Issue Triager
src/triage_ai.py

Queries OpenAI to classify issues and detect missing reproduction steps.
CLI entry point.
"""

import os
import sys
import json
import argparse
from dotenv import load_dotenv
import openai

from .github_client import RepoClient

load_dotenv()

def analyze_issue(title: str, body: str) -> dict:
    """Classifies issues into bug/enhancement/question/invalid and checks for repro steps."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        return {"category": "question", "needs_info": False, "reply_comment": ""}
        
    client = openai.OpenAI(api_key=key)
    
    system_prompt = (
        "You are an Open Source Maintainer Assistant.\n"
        "Evaluate the GitHub issue title and description details.\n"
        "1. Classify the issue into one of: 'bug', 'enhancement', 'question', 'invalid'.\n"
        "2. If it is classified as a 'bug' but contains absolutely no steps to reproduce, code snippets, or logs, set 'needs_info' to true.\n"
        "3. If 'needs_info' is true, draft a polite auto-reply comment asking the reporter for reproduction details.\n"
        "Return a JSON object containing exactly these fields:\n"
        "  'category': string ('bug', 'enhancement', 'question', 'invalid')\n"
        "  'needs_info': boolean\n"
        "  'reply_comment': string (drafted reply or blank)"
    )
    
    user_prompt = f"ISSUE TITLE: {title}\nISSUE DESCRIPTION:\n{body}"
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.2,
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content.strip())
    except Exception as e:
        print(f"⚠️ OpenAI issue triage failed: {e}")
        return {"category": "question", "needs_info": False, "reply_comment": ""}

def main():
    parser = argparse.ArgumentParser(description="AI GitHub Issue Triager")
    parser.add_argument("repo", help="Repository path (e.g. owner/repo-name).")
    parser.add_argument("--apply", action="store_true", help="Set flag to apply actions on GitHub. Runs in dry-run mode otherwise.")
    
    args = parser.parse_args()
    
    client = RepoClient(args.repo)
    
    print(f"🕷️ Fetching unlabelled issues for: {args.repo}...")
    issues = client.fetch_unlabelled_issues()
    
    if not issues:
        print("🎉 No unlabelled issues found.")
        sys.exit(0)
        
    print(f"🧠 Triaging {len(issues)} issues...")
    
    for issue in issues:
        title = issue["title"]
        body = issue["body"]
        num = issue["number"]
        author = issue["author"]
        
        # Security: Skip bots
        if "[bot]" in author:
            print(f"⏩ Skipping Issue #{num} (Opened by bot user: {author})")
            continue
            
        print(f"\nEvaluating #{num}: '{title}' by {author}")
        analysis = analyze_issue(title, body)
        
        category = analysis.get("category", "question")
        needs_info = analysis.get("needs_info", False)
        reply = analysis.get("reply_comment", "")
        
        # Decide label
        label_to_apply = category
        if needs_info:
            label_to_apply = "needs-info"
            
        print(f"   Triage Recommendation: Label as '{label_to_apply}'")
        if reply:
            print(f"   Reply comment draft: \"{reply[:100]}...\"")
            
        if args.apply:
            client.apply_action(issue, label_to_apply, reply if needs_info else None)
        else:
            print("   ℹ️ [DRY RUN] Use --apply to execute updates on GitHub.")

if __name__ == "__main__":
    main()
