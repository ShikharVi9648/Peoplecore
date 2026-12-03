import sys
import unittest
from datetime import date, time, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app.attendance import AttendanceInputError, overlaps, shift_interval

class AttendanceTests(unittest.TestCase):
    def test_overnight_shift_uses_next_day(self):
        start, end = shift_interval(date(2026, 12, 3), time(22), time(6), 'Asia/Kolkata')
        self.assertEqual(start, start.replace(hour=16, minute=30))
        self.assertEqual(end.date(), date(2026, 12, 4))
        self.assertEqual(end.hour, 0)
    def test_invalid_timezone_rejected(self):
        with self.assertRaisesRegex(AttendanceInputError, 'timezone'):
            shift_interval(date(2026, 1, 1), time(9), time(17), 'Mars/Olympus')
    def test_leave_overlap_is_inclusive(self):
        self.assertTrue(overlaps(date(2026,1,1),date(2026,1,5),date(2026,1,5),date(2026,1,6)))
    def test_non_overlapping_leave(self):
        self.assertFalse(overlaps(date(2026,1,1),date(2026,1,5),date(2026,1,6),date(2026,1,8)))

if __name__ == '__main__': unittest.main()
