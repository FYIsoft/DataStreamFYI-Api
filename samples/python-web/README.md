# DataStream FYI Python Web App Sample

A minimal Flask web application demonstrating direct REST API integration with DataStream FYI. It surfaces balances and journals in a browser experience you can extend.

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# edit .env with API key, tenant ID, and base URL
python app.py
```

Then open [http://localhost:5000](http://localhost:5000).

## Features
- Authenticated calls with API key + tenant headers
- Filter balances by company, calendar, period, and GL segment
- Journal drill-down for a selected account
- Basic chart visualization built with the bundled static assets

## API Endpoints Used
- `GET /api/companies`
- `GET /api/calendar-periods`
- `GET /api/reporting-segments`
- `GET /api/balances`
- `GET /api/journals/{accountKey}`

Refer to the [API documentation portal](https://datastream.fyisoft.com/) for full schema descriptions.

## Testing
Run unit tests with:
```bash
python -m unittest discover -v
```

## Project Files
- `app.py` – Flask routes and orchestration logic
- `client.py` – Requests-based wrapper with shared headers and error handling
- `templates/` – HTML templates rendered by Flask
- `static/` – CSS and assets
- `.env.example` – Environment template (copy to `.env` locally)

## Caveats
This is a learning sample. Add production-grade authentication, request throttling, and secure secret storage before deploying.

See the [samples index](../../docs/samples.md) for additional examples and contribution guidelines.
