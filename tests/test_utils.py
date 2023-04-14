"""Tests for utility functions."""

from bbb_crawler.utils import get_random_headers


class TestGetRandomHeaders:
    def test_returns_user_agent(self):
        headers = get_random_headers()
        assert "User-Agent" in headers
        assert len(headers["User-Agent"]) > 0

    def test_returns_different_agents(self):
        agents = {get_random_headers()["User-Agent"] for _ in range(50)}
        assert len(agents) > 1
