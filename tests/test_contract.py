"""Contract tests for Smart Calendar Scheduler."""
import pytest
from datetime import datetime, timedelta
from scheduler import Event, Scheduler

def test_event_creation():
    event = Event("Meeting", timedelta(hours=1), priority=2)
    assert event.name == "Meeting"
    assert event.duration == timedelta(hours=1)

def test_schedule_single_event():
    s = Scheduler(day_start=9, day_end=17)
    s.add_event(Event("Standup", timedelta(minutes=30)))
    result = s.schedule(datetime(2026, 1, 5))
    assert len(result) == 1
    assert result[0]["name"] == "Standup"

def test_schedule_respects_capacity():
    s = Scheduler(day_start=9, day_end=10)  # 1-hour window
    s.add_event(Event("A", timedelta(hours=1)))
    s.add_event(Event("B", timedelta(hours=1)))
    result = s.schedule(datetime(2026, 1, 5))
    assert len(result) <= 1  # can't fit both
