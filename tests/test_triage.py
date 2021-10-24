import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from github_client import RepoClient

def test_mock_github_ingest_bot_skipping():
    client = RepoClient("mock/repo")
    issues = client.fetch_unlabelled_issues()
    
    # We should get 3 issues back in mock mode
    assert len(issues) == 3
    # Check bot user issue identification
    assert any("[bot]" in issue["author"] for issue in issues)
