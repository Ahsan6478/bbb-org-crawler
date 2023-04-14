"""Tests for JSON flattener."""

from bbb_crawler.exporters.json_flattener import flatten


class TestFlatten:
    def test_flat_dict(self):
        result = flatten({"name": "Acme", "rating": "A+"})
        assert result == [{"name": "Acme", "rating": "A+"}]

    def test_nested_dict(self):
        result = flatten({"address": {"city": "NY", "state": "NY"}})
        assert result == [{"address_city": "NY", "address_state": "NY"}]

    def test_list_of_dicts(self):
        data = [{"a": 1}, {"b": 2}]
        result = flatten(data)
        assert len(result) == 2
        assert result[0] == {"a": 1}
        assert result[1] == {"b": 2}

    def test_nested_list(self):
        result = flatten({"tags": ["plumber", "licensed"]})
        assert result == [{"tags_0": "plumber", "tags_1": "licensed"}]

    def test_deeply_nested(self):
        result = flatten({"a": {"b": {"c": "deep"}}})
        assert result == [{"a_b_c": "deep"}]

    def test_empty_list(self):
        assert flatten([]) == []

    def test_empty_dict(self):
        assert flatten({}) == [{}]

    def test_mixed_types(self):
        data = {"name": "Test", "count": 5, "active": True, "value": None}
        result = flatten(data)
        assert result == [{"name": "Test", "count": 5, "active": True, "value": None}]
