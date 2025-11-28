from pydantic import BaseModel, EmailStr
from typing import Optional

class AvailabilityRequest(BaseModel):
    date: str
    appointment_type: str

class Patient(BaseModel):
    name: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None

class BookingRequest(BaseModel):
    appointment_type: str
    date: str
    start_time: str
    patient: Patient
    reason: Optional[str] = None

class BookingResponse(BaseModel):
    booking_id: str
    status: str
    confirmation_code: str
    details: dict
