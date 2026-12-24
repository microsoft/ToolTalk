"""Check how repeated unmatched calls are classified."""
import json
import sys

import pytest

from tooltalk.evaluation import calculate_error_types


@pytest.mark.parametrize("required, attempted, planning, bad_call", [
    (2, 1, 1, 0),
    (1, 1, 0, 1),
    (1, 2, 0, 1),
])
def test_repeated_unmatched_calls(tmp_path, monkeypatch, required, attempted, planning, bad_call):
    dataset = tmp_path / "conversation.json"
    metrics = tmp_path / "metrics.json"
    call = {"request": {"api_name": "SearchInbox"}, "match": False}
    turn = {
        "role": "assistant",
        "apis": [call] * required,
        "predictions": [dict(call, role="api")] * attempted,
    }
    dataset.write_text(json.dumps({"metrics": {"success": False}, "conversation": [turn]}))
    monkeypatch.setattr(sys, "argv", ["calculate_error_types", "--dataset", str(dataset), "--metrics", str(metrics)])

    calculate_error_types.main()

    assert json.loads(metrics.read_text()) == {
        "over-trigger": 0,
        "bad planning": planning,
        "bad call": bad_call,
    }
