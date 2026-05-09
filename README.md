# Application Tracker

A full-stack job application tracking system built using FastAPI, SQLite, HTML, CSS, and JavaScript.

The application allows users to manage job applications, update recruitment progress, search applications by company, and view top-priority opportunities using a custom scoring system.

---

## Features

### Application Management
- Add new job applications
- Delete applications
- View all stored applications

### Status Tracking
Supported statuses:
- Applied
- OA
- Interview
- Offer
- Rejected

### Valid Status Transitions
The backend enforces realistic application flow transitions:

```text
Applied -> OA / Rejected
OA -> Interview / Rejected
Interview -> Offer / Rejected
```

Invalid transitions are blocked through backend validation.

### Search Functionality
- Search applications by company name
- Reset to view all applications

### Priority Ranking System
Top applications are ranked using:
- Current application status
- Waiting time since application date

Rejected applications are excluded from priority ranking.

Duplicate companies are filtered in the Top Priority section so only the strongest active application appears.

### Responsive Dashboard UI
- Glassmorphism-inspired interface
- Dynamic row coloring based on status
- Real-time updates without page reload
- Top Priority dashboard cards

---

## Tech Stack

### Backend
- FastAPI
- Python
- SQLite

### Frontend
- HTML
- CSS
- Vanilla JavaScript

---

## Project Structure

```text
application-tracker/
│
├── backend/
│   ├── main.py
│   └── database.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   ├── script.js
│   └── bg.jpg
│
├── applications.db
├── requirements.txt
├── LICENSE
└── README.md
```

---

## API Endpoints

### Get All Applications

```http
GET /applications
```

---

### Add Application

```http
POST /applications
```

Request body:

```json
{
  "company": "Google",
  "role": "SWE",
  "status": "Applied",
  "date_applied": "2026-05-01",
  "notes": "Applied through referral"
}
```

---

### Update Application Status

```http
PUT /applications/{app_id}
```

Request body:

```json
{
  "new_status": "Interview"
}
```

---

### Delete Application

```http
DELETE /applications/{app_id}
```

---

### Search By Company

```http
GET /applications/company/{company}
```

---

### Get Top Priority Applications

```http
GET /applications/top/{k}
```

Example:

```http
GET /applications/top/3
```

---

## Running the Project

### 1. Clone the repository

```bash
git clone https://github.com/codeengine67/application-tracker.git
cd application-tracker
```

---

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Run the backend server

```bash
uvicorn backend.main:app --reload
```

Backend runs on:

```text
http://127.0.0.1:8000
```

---

### 4. Run the frontend

Open `frontend/index.html`

or use a local server:

```bash
python3 -m http.server 5500
```

---

## Future Improvements

- Authentication system
- Sorting and filtering
- Email reminders
- Dark/light themes
- Data visualization dashboard
- Deployment using Docker and cloud hosting

---

Author

Parijat Dey
<br>GitHub: https://github.com/codeengine67

## License
This project is licensed under the MIT License.