"""
Copyright (c) Microsoft Corporation.
Licensed under the MIT license.
"""
import pytest

from tooltalk.apis.calendar import ModifyEvent


@pytest.fixture
def calendar():
    accounts = {"alice": {"username": "alice", "session_token": "fixture"}}
    event = {"name": "Planning", "start_time": "2026-06-01 10:00:00", "end_time": "2026-06-01 11:00:00"}
    return ModifyEvent(accounts, "2026-05-01 00:00:00", {"alice": {"meeting": event}})


@pytest.mark.parametrize("start,end", [
    ("2026-06-02 10:00:00", "2026-06-02 09:00:00"),
    ("2026-04-02 10:00:00", "2026-04-02 11:00:00"),
    ("2026-06-02 10:00:00", None),
    (None, "2026-06-02 11:00:00"),
])
def test_rejected_reschedule_preserves_event(calendar, start, end):
    original = calendar.database["alice"]["meeting"].copy()
    result = calendar(session_token="fixture", event_id="meeting", new_name="Review",
                      new_start_time=start, new_end_time=end)
    assert result["exception"]
    assert calendar.database["alice"]["meeting"] == original


def test_rename_without_rescheduling(calendar):
    result = calendar(session_token="fixture", event_id="meeting", new_name="Review")
    assert result["exception"] is None
    assert calendar.database["alice"]["meeting"]["name"] == "Review"


def test_rename_and_reschedule(calendar):
    start, end = "2026-06-02 10:00:00", "2026-06-02 11:00:00"
    result = calendar(session_token="fixture", event_id="meeting", new_name="Review",
                      new_start_time=start, new_end_time=end)
    assert result["exception"] is None
    assert calendar.database["alice"]["meeting"] == {"name": "Review", "start_time": start, "end_time": end}
