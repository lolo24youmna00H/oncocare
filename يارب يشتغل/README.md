# OncoCare - Cancer Patient Management System

OncoCare is a secure, full-stack web application for managing cancer patient records. It allows medical staff to enter patient data, view records, and analyze statistics.

## Features
- **Secure Authentication**: Login system for doctors/staff.
- **Patient Management**: Add and view patient records.
- **Data Analysis**: Visual dashboard with charts for cancer types, stages, and age groups.
- **Search & Filter**: Easily find patients by name or condition.
- **Responsive Design**: "Baby Blue" and "Light Pink" medical theme, works on all devices.

## Running the Application

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the App**
   ```bash
   python app.py
   ```
   The application will start at `http://127.0.0.1:5000`.

## Default Credentials
- **Username**: `doctor`
- **Password**: `password`

## Technology Stack
- **Backend**: Python (Flask), SQLAlchemy
- **Frontend**: HTML5, Bootstrap 5, Custom CSS
- **Database**: SQLite
- **Charts**: Chart.js
