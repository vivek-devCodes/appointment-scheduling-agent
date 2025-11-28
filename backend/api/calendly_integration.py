from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from typing import List
from ..tools.availability_tool import generate_slots_for_date
from ..tools.booking_tool import create_booking
from ..models.schemas import BookingRequest, BookingResponse

router = APIRouter(prefix="/api/calendly", tags=["calendly"])

@router.get("/availability")
def availability(date: str = Query(...), appointment_type: str = Query(...)):
    try:
        slots = generate_slots_for_date(date, appointment_type)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    if not slots:
        return {"date": date, "available_slots": [], "message": "No working hours or slots for this date."}
    return {"date": date, "available_slots": slots}

@router.post("/book", response_model=BookingResponse)
def book(req: BookingRequest):
    # attempt to create booking
    booking = create_booking(req.appointment_type, req.date, req.start_time, req.patient.dict(), req.reason)
    if booking is None:
        raise HTTPException(status_code=409, detail="Selected slot is not available or conflicts with existing booking.")
    return {
        "booking_id": booking["booking_id"],
        "status": booking["status"],
        "confirmation_code": booking["confirmation_code"],
        "details": booking
    }
