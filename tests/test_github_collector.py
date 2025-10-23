# tests/test_github_collector.py
import pytest
from src.collectors.github_collector import GitHubCollector

def test_github_collect():
    collector = GitHubCollector()
    data = collector.collect("octocat")
    assert "repo" in data
