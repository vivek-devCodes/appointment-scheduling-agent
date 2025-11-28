import json
import uuid
from pathlib import Path
from datetime import datetime, timedelta

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data"
SCHEDULE_PATH = DATA_DIR / "doctor_schedule.json"
BOOKINGS_PATH = DATA_DIR / "bookings.json"

def load_schedule():
    with open(SCHEDULE_PATH, "r") as f:
        return json.load(f)

def load_bookings():
    if BOOKINGS_PATH.exists():
        try:
            with open(BOOKINGS_PATH, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []
    return []

def save_booking(booking):
    bookings = load_bookings()
    bookings.append(booking)
    with open(BOOKINGS_PATH, "w") as f:
        json.dump(bookings, f, indent=2)
    return booking

def check_conflict(date_str, start_time_str, appointment_type):
    sched = load_schedule()
    durations = sched.get("appointment_durations", {})
    duration_min = durations.get(appointment_type)
    if duration_min is None:
        raise ValueError("Unknown appointment type")

    start_dt = datetime.strptime(f"{date_str} {start_time_str}", "%Y-%m-%d %H:%M")
    end_dt = start_dt + timedelta(minutes=duration_min)

    # check existing in schedule
    for appt in sched.get("existing_appointments", []):
        if appt.get("date") != date_str:
            continue
        appt_start = datetime.strptime(f"{date_str} {appt['start_time']}", "%Y-%m-%d %H:%M")
        appt_end = datetime.strptime(f"{date_str} {appt['end_time']}", "%Y-%m-%d %H:%M")
        if start_dt < appt_end and appt_start < end_dt:
            return True

    # check bookings.json
    bookings = load_bookings()
    for b in bookings:
        if b.get("date") != date_str:
            continue
        b_start = datetime.strptime(f"{date_str} {b['start_time']}", "%Y-%m-%d %H:%M")
        b_end = datetime.strptime(f"{date_str} {b['end_time']}", "%Y-%m-%d %H:%M")
        if start_dt < b_end and b_start < end_dt:
            return True

    return False

def create_booking(appointment_type, date, start_time, patient, reason=None):
    sched = load_schedule()
    duration_min = sched["appointment_durations"][appointment_type]
    start_dt = datetime.strptime(f"{date} {start_time}", "%Y-%m-%d %H:%M")
    end_dt = start_dt + timedelta(minutes=duration_min)

    if check_conflict(date, start_time, appointment_type):
        return None

    booking_id = f"APPT-{uuid.uuid4().hex[:8].upper()}"
    confirmation_code = uuid.uuid4().hex[:6].upper()
    booking = {
        "booking_id": booking_id,
        "status": "confirmed",
        "confirmation_code": confirmation_code,
        "appointment_type": appointment_type,
        "date": date,
        "start_time": start_time,
        "end_time": end_dt.strftime("%H:%M"),
        "patient": patient,
        "reason": reason
    }
    save_booking(booking)
    return booking
