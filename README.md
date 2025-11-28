# Appointment Scheduling Agent

This is a simple web-based appointment scheduling application that allows users to check for available appointment slots and book them. The application consists of a FastAPI backend that exposes an API for managing appointments and a basic HTML/JavaScript frontend for user interaction.

## Features

*   Check for available appointment slots based on date and appointment type.
*   Book an appointment for a specific time slot.
*   Simple and intuitive user interface.
*   FastAPI-based backend for efficient and scalable performance.

## Getting Started

These instructions will get you a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

*   Python 3.7+
*   pip

### Installation

1.  Clone the repository:

    ```bash
    git clone https://github.com/your-username/appointment-scheduling-agent.git
    ```

2.  Navigate to the project directory:

    ```bash
    cd appointment-scheduling-agent
    ```

3.  Create a virtual environment:

    ```bash
    python -m venv venv
    ```

4.  Activate the virtual environment:

    *   On Windows:

        ```bash
        venv\Scripts\activate
        ```

    *   On macOS and Linux:

        ```bash
        source venv/bin/activate
        ```

5.  Install the required dependencies:

    ```bash
    pip install -r requirements.txt
    ```

### Running the Application

1.  Start the backend server:

    ```bash
    python backend/main.py
    ```

    The backend server will be running at `http://localhost:8000`.

2.  Open the `frontend/index.html` file in your web browser to access the application.

## API Endpoints

The following API endpoints are available:

*   `GET /`: Returns a welcome message.
*   `GET /api/calendly/availability`: Checks for available appointment slots.
    *   Query Parameters:
        *   `date` (str): The date to check for availability (e.g., "2024-07-31").
        *   `appointment_type` (str): The type of appointment (e.g., "consultation").
*   `POST /api/calendly/book`: Books an appointment.
    *   Request Body:
        *   `appointment_type` (str): The type of appointment.
        *   `date` (str): The date of the appointment.
        *   `start_time` (str): The start time of the appointment.
        *   `patient` (dict): A dictionary containing patient information (name, email, phone).
        *   `reason` (str): The reason for the appointment.

## Project Structure

```
appointment-scheduling-agent/
├── backend/
│   ├── api/
│   │   └── calendly_integration.py
│   ├── models/
│   │   └── schemas.py
│   ├── tools/
│   │   ├── availability_tool.py
│   │   └── booking_tool.py
│   └── main.py
├── data/
│   ├── bookings.json
│   └── doctor_schedule.json
├── frontend/
│   └── index.html
├── .env.example
├── README.md
└── requirements.txt
```

## Dependencies

*   [FastAPI](https.fastapi.tiangolo.com/): A modern, fast (high-performance) web framework for building APIs with Python 3.7+ based on standard Python type hints.
*   [Uvicorn](https://www.uvicorn.org/): An ASGI server implementation, for use with FastAPI.
*   [python-dotenv](https://github.com/theskumar/python-dotenv): Reads key-value pairs from a `.env` file and can set them as environment variables.
*   [Pydantic](httpshttps://pydantic-docs.helpmanual.io/): Data validation and settings management using Python type annotations.
