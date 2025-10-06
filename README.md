# 📊 Attendance Tracker

A comprehensive web-based attendance management system built with Flask, featuring real-time attendance tracking, automated notifications, and detailed analytics.

## ✨Features

- **Real-time Attendance Tracking**: Mark attendance with timestamps and status (Present/Absent/Late)
- **Student Management**: Add, edit, and delete student records
- **Class Session Management**: Create and manage attendance sessions with automatic date/time tracking
- **Bulk Operations**: Mark all students present/absent with a single click
- **Search & Filter**: Quickly find students and filter attendance records

## Technology Stack

- **Backend**: Flask (Python web framework)
- **Database**: CSV
- **Frontend**: HTML, CSS, JavaScript

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)
- Gmail account (for email notifications)

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Attendance-tracker
   ```
   
2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```
   Access the application at `http://localhost:5000`

