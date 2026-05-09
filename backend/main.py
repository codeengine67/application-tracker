from fastapi import FastAPI
from pydantic import BaseModel
from datetime import date
from backend.database import get_connection, create_table
from fastapi import HTTPException, status
from enum import Enum
import heapq
class Status(str, Enum):
    Applied = "Applied"
    OA = "OA"
    Interview = "Interview"
    Offer = "Offer"
    Rejected = "Rejected"
app = FastAPI()
create_table()
class Application(BaseModel):
    company: str
    role: str
    status: Status
    date_applied: date
    notes: str | None = None
class StatusUpdate(BaseModel):
    new_status: Status
@app.get("/")
def root():
    return {"message": "Backend is running ..."}
#applications=[]
#company_index={}
@app.post("/applications")
def add_application(app_data: Application):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO applications (company, role, status, date_applied, notes)
        VALUES (?, ?, ?, ?, ?)
    """, (
        app_data.company,
        app_data.role,
        app_data.status.value,
        str(app_data.date_applied),
        app_data.notes
    ))

    conn.commit()
    conn.close()

    return {"message": "Application saved to database"}
@app.get("/applications")
def get_applications():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM applications")
    rows = cursor.fetchall()

    conn.close()

    result = []
    for row in rows:
        result.append({
            "id": row[0],
            "company": row[1],
            "role": row[2],
            "status": row[3],
            "date_applied": row[4],
            "notes": row[5]
        })

    return result
def priority_score(app):
    days_waiting = (date.today() - date.fromisoformat(app["date_applied"])).days

    status_weight = {
        "Applied": 2,
        "OA": 4,
        "Interview": 6,
        "Offer": 10,
        "Rejected": -5
    }

    return days_waiting * status_weight.get(app["status"], 1)
@app.get("/applications/company/{company}")
def search_by_company(company: str):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM applications WHERE company = ?",
        (company,)
    )
    rows = cursor.fetchall()
    conn.close()

    return [
        {
            "id": r[0],
            "company": r[1],
            "role": r[2],
            "status": r[3],
            "date_applied": r[4],
            "notes": r[5]
        }
        for r in rows
    ]
@app.get("/applications/top/{k}")
def top_k_applications(k: int):

    apps = get_applications()

    heap = []
    seen_companies = set()

    sorted_apps = sorted(
        apps,
        key=priority_score,
        reverse=True
    )

    for app in sorted_apps:

        if app["status"] == "Rejected":
            continue

        if app["company"] in seen_companies:
            continue

        seen_companies.add(app["company"])

        heapq.heappush(
            heap,
            (-priority_score(app), app)
        )

    result = []

    for _ in range(min(k, len(heap))):
        result.append(heapq.heappop(heap)[1])

    return result
ALLOWED_TRANSITIONS = {
    "Applied": {"OA", "Rejected"},
    "OA": {"Interview", "Rejected"},
    "Interview": {"Offer", "Rejected"},
    "Offer": set(),
    "Rejected": set()
}

def is_valid_transition(old_status, new_status):
    return new_status in ALLOWED_TRANSITIONS.get(old_status, set())

@app.get("/status-transitions/{current_status}")
def get_status_transitions(current_status: str):
    return list(ALLOWED_TRANSITIONS.get(current_status, set()))

@app.put("/applications/{app_id}")
def update_application_status(app_id: int, update: StatusUpdate):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM applications WHERE id = ?",
        (app_id,)
    )
    row = cursor.fetchone()

    if not row:
        conn.close()
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Application not found"
        )

    old_status = row[3]
    new_status = update.new_status.value

    if not is_valid_transition(old_status, new_status):
        conn.close()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid transition from {old_status} to {new_status}"
        )

    cursor.execute(
        "UPDATE applications SET status = ? WHERE id = ?",
        (new_status, app_id)
    )

    conn.commit()
    conn.close()

    return {
        "id": app_id,
        "old_status": old_status,
        "new_status": new_status
    }
@app.delete("/applications/{app_id}")
def delete_application(app_id: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM applications WHERE id = ?",
        (app_id,)
    )

    if cursor.rowcount == 0:
        conn.close()
        raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Application not found"
    )

    conn.commit()
    conn.close()

    return {"message": "Application deleted"}
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)