"""
Copyright (c) Microsoft Corporation.
Licensed under the MIT license.
"""
import pytest

from tooltalk.apis import reminder


@pytest.mark.parametrize("predicted, expected, matches", [
    (None, "2026-10-01 09:00:00", False),
    ("2026-10-01 09:00:00", None, False),
    (None, None, True),
    ("2026-10-01 12:00:00", "2026-10-01 09:00:00", True),
    ("2026-10-02 09:00:00", "2026-10-01 09:00:00", False),
])
def test_reminder_due_date(monkeypatch, predicted, expected, matches):
    monkeypatch.setattr(reminder, "semantic_str_compare", lambda a, b: float(a == b))

    def record(date):
        return {"exception": None, "request": {"parameters": {"due_date": date, "task": "Call Sam"}}}

    assert reminder.AddReminder.check_api_call_correctness(record(predicted), record(expected)) is matches
