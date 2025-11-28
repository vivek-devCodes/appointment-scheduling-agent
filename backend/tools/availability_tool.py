import json
from datetime import datetime, timedelta, time
from pathlib import Path
from typing import List, Dict

ROOT = Path(__file__).resolve().parents[2]   # go up to project root
DATA_PATH = ROOT / "data" / "doctor_schedule.json"

def load_schedule():
    with open(DATA_PATH, "r") as f:
        return json.load(f)

def time_from_str(s: str):
    return datetime.strptime(s, "%H:%M").time()

def slot_to_str(dt_time):
    return dt_time.strftime("%H:%M")

def get_weekday_key(date_str: str):
    dt = datetime.strptime(date_str, "%Y-%m-%d")
    return dt.strftime("%a").lower()[:3]  # "mon", "tue", etc.

def generate_slots_for_date(date_str: str, appointment_type: str) -> List[Dict]:
    sched = load_schedule()
    durations = sched.get("appointment_durations", {})
    interval = sched.get("slot_interval_minutes", 15)
    duration_min = durations.get(appointment_type)
    if duration_min is None:
        raise ValueError(f"Unknown appointment type: {appointment_type}")

    weekday = get_weekday_key(date_str)
    if weekday not in sched["working_hours"]:
        return []

    start_str, end_str = sched["working_hours"][weekday]
    start_dt = datetime.strptime(f"{date_str} {start_str}", "%Y-%m-%d %H:%M")
    end_dt = datetime.strptime(f"{date_str} {end_str}", "%Y-%m-%d %H:%M")

    # Gather existing bookings from schedule and separate bookings.json
    existing = list(sched.get("existing_appointments", []))
    bookings_file = Path(__file__).resolve().parents[1] / "data" / "bookings.json"
    if bookings_file.exists():
        try:
            with open(bookings_file, "r") as bf:
                from_bookings = json.load(bf)
                existing += [b for b in from_bookings if b.get("date") == date_str]
        except json.JSONDecodeError:
            pass

    # helper to check conflict
    def is_conflict(slot_start: datetime, slot_end: datetime):
        for appt in existing:
            if appt.get("date") != date_str:
                continue
            appt_start = datetime.strptime(f"{date_str} {appt['start_time']}", "%Y-%m-%d %H:%M")
            appt_end = datetime.strptime(f"{date_str} {appt['end_time']}", "%Y-%m-%d %H:%M")
            # overlap check
            if slot_start < appt_end and appt_start < slot_end:
                return True
        return False

    slots = []
    cur = start_dt
    while cur + timedelta(minutes=duration_min) <= end_dt:
        slot_end = cur + timedelta(minutes=duration_min)
        available = not is_conflict(cur, slot_end)
        slots.append({
            "start_time": slot_to_str(cur.time()),
            "end_time": slot_to_str(slot_end.time()),
            "available": available
        })
        # step by slot interval (e.g., every 15 min)
        cur = cur + timedelta(minutes=interval)
    return slots
