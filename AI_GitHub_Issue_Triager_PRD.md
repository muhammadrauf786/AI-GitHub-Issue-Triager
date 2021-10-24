# Product Requirements Document (PRD)

**Project Title:** Day 049 - AI GitHub Issue Triager
**Category:** Python - Autonomous AI Web Scrapers & Agents
**Target Audience:** Open Source Maintainers, Engineering Managers.

## 1. Executive Summary & Objective
The "AI GitHub Issue Triager" automates repository management. It connects to a GitHub repository, reads newly opened issues, and uses an LLM to categorize them as `bug`, `enhancement`, `question`, or `invalid`. It can then automatically apply the correct GitHub labels via the API and post a polite, automated reply if the issue lacks reproduction steps.

## 2. Core Features & Capabilities
- **GitHub API Integration:** Uses `PyGithub` to fetch open issues lacking labels.
- **AI Triage Logic:** The LLM reads the issue body and determines the intent. If it's a bug report but lacks a stack trace or steps to reproduce, the AI flags it as "needs-info".
- **Automated Actions:** Applies labels (e.g., `bug`, `good first issue`) and optionally posts a drafted comment.
- **Dry-Run Default:** By default, it just outputs a terminal table of what actions it *would* take, requiring a `--apply` flag to actually interact with GitHub.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Object-Oriented Bot.
- **Argument Parsing:** `argparse`.
- **Dependencies:** `python-dotenv`, `openai`, `PyGithub`.

### 3.1 Required Directory Structure
```text
Day_049_AI_GitHub_Issue_Triager/
├── Day_049_AI_GitHub_Issue_Triager_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── github_client.py
│   └── triage_ai.py
└── tests/
    ├── __init__.py
    └── test_triage.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Open Source Infrastructure" style. Emphasizes saving maintainer burnout.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initialize GitHub Issue Triager`.
  - **Commit 2:** Message: `Add PyGithub wrapper for fetching issues`.
  - **Commit 3:** Message: `Add LLM logic for label categorization and automated replies`.

## 5. Security & Edge Cases
- **Infinite Reply Loops:** If two bots are interacting on an issue, they might trigger each other endlessly. The bot must strictly ignore issues where the last commenter is itself or another known bot (`[bot]`).
- **Token Security:** The `GITHUB_TOKEN` must have the principle of least privilege (only allowed to read issues and manage labels/comments, not push code).
