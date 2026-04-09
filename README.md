# Loan Eligibility & Risk Scoring API

A Flask-based REST API for loan eligibility assessment and risk scoring.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure database:
   - Copy `.env.example` to `.env`
   - Update database credentials

3. Initialize database:
```bash
python init_db.py
```

4. Run the application:
```bash
python app.py
```

## API Endpoints

- `POST /api/applications` - Submit loan application
- `GET /api/applications/<id>` - Get application details
- `GET /api/applications` - List all applications
- `GET /api/dashboard` - View dashboard statistics

## Database

Uses SQL Server with two tables:
- `applicants` - Stores applicant information
- `loan_results` - Stores eligibility and risk scores
