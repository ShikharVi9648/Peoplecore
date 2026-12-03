"""Time-zone-aware shift helpers; timestamps are normalized to UTC."""
from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

class AttendanceInputError(ValueError):
    pass

def shift_interval(work_date: date, start: time, end: time, timezone_name: str) -> tuple[datetime, datetime]:
    try:
        zone = ZoneInfo(timezone_name)
    except ZoneInfoNotFoundError as exc:
        raise AttendanceInputError("Unknown IANA timezone") from exc
    start_local = datetime.combine(work_date, start, tzinfo=zone)
    end_date = work_date + timedelta(days=1) if end <= start else work_date
    end_local = datetime.combine(end_date, end, tzinfo=zone)
    start_utc, end_utc = start_local.astimezone(timezone.utc), end_local.astimezone(timezone.utc)
    if end_utc <= start_utc:
        raise AttendanceInputError("Shift duration must be positive")
    return start_utc, end_utc

def overlaps(start: date, end: date, other_start: date, other_end: date) -> bool:
    if end < start or other_end < other_start:
        raise AttendanceInputError("Date range end must not precede start")
    return start <= other_end and other_start <= end
