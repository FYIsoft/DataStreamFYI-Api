# DataStream FYI Python Web App Sample

A minimal Flask web application demonstrating direct REST API integration with DataStream FYI APIs.

## Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure environment:**
   ```bash
   cp .env.example .env
   # Edit .env with your API credentials
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

4. **Open browser:**
   ```
   http://localhost:5000
   ```

## Features

- Direct API integration (no fallbacks)
- Simple balance filtering and display
- Journal drill-down functionality
- Basic bar chart visualization
- Error handling with direct error display

## API Endpoints Used

- `/api/Company` - Get available companies
- `/api/CalendarPeriod` - Get years and periods
- `/api/ReportingSegment` - Get sites, accounts, entities
- `/api/Balance` - Get balance data with filtering
- `/api/Journal/{accountKey}` - Get journal entries

## Testing

Run unit tests:
```bash
python -m unittest test_app.py -v
```

## Files

- `app.py` (158 lines) - Flask routes and API calls
- `client.py` (40 lines) - Simple requests wrapper
- `templates/index.html` - Filter form and balance table
- `templates/journals.html` - Journal entries table
- `static/style.css` (23 lines) - Basic styling
- `requirements.txt` - Dependencies
- `.env.example` - Environment template

Total Python code: 198 lines (under 200 limit)

## Purpose

This is a **SAMPLE APPLICATION** for developers to understand DataStream FYI API usage. It is intentionally minimal and not production-ready.