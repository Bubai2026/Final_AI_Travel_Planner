from evaluation.metrics import args_match, reciprocal_rank, tools_match, ungrounded


def test_reciprocal_rank():
    assert reciprocal_rank(["a", "b"], "b") == 0.5
    assert reciprocal_rank(["a"], "z") == 0


def test_tool_scoring():
    calls = [{"name": "search_hotels", "args": {"city": "goa", "max_price": 5000.0}}]
    expected = {"search_hotels": {"city": "Goa", "max_price": 5000}}
    assert tools_match(expected, calls) and args_match(expected, calls)
    assert not tools_match({}, calls)


def test_ungrounded():
    assert ungrounded("Take SM101 or SM999", "SM101") == {"SM999"}
    assert not ungrounded(r"Sample Goa Grand 4\*", "Sample Goa Grand 4*")
