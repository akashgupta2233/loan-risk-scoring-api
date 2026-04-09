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

### Submit Application
`POST /api/applications`

Request body:
```json
{
  "name": "John Doe",
  "age": 35,
  "income": 75000,
  "employment_status": "employed",
  "credit_score": 720,
  "existing_emis": 15000
}
```

### Get Application Details
`GET /api/applications/<id>`

### List All Applications
`GET /api/applications/list`

### Dashboard Statistics
`GET /api/dashboard`

## Testing

Run the test script (after starting the server):
```bash
python test_api.py
```

## Database

Uses SQL Server with two tables:
- `applicants` - Stores applicant information
- `loan_results` - Stores eligibility and risk scores
