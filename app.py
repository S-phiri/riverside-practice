# app.py -- Riverside Tool Library (practice copy)
# Fixed so far: SQL injection in search (#2), admin login + minimal export (#1, #4).
# Other findings are still deliberately unfixed.
# members: id, full_name, email, phone, date_of_birth, home_address, id_number, joined_at
# loans: id, tool_id, member_id, borrowed_at, returned_at

import os
import secrets
from typing import Annotated

import psycopg2
from fastapi import Depends, FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")

DB_URL = "postgresql://admin:Riverside2024!@127.0.0.1:5433/tools"
conn = psycopg2.connect(DB_URL)

security = HTTPBasic()


def require_admin(credentials: Annotated[HTTPBasicCredentials, Depends(security)]):
    expected_user = os.environ.get("ADMIN_USER", "")
    expected_password = os.environ.get("ADMIN_PASSWORD", "")
    user_ok = secrets.compare_digest(credentials.username.encode(), expected_user.encode())
    password_ok = secrets.compare_digest(credentials.password.encode(), expected_password.encode())
    if not (expected_password and user_ok and password_ok):
        raise HTTPException(
            status_code=401,
            detail="Not authorised",
            headers={"WWW-Authenticate": "Basic"},
        )
    return credentials.username


@app.get("/tools", response_class=HTMLResponse)
def list_tools(request: Request, q: str = ""):
    cur = conn.cursor()
    cur.execute("SELECT id, name, description FROM tools WHERE name ILIKE %s", (f"%{q}%",))
    tools = cur.fetchall()
    result = []
    for t in tools:
        cur.execute(f"SELECT m.full_name FROM loans l JOIN members m ON m.id = l.member_id WHERE l.tool_id = {t[0]} AND l.returned_at IS NULL")
        row = cur.fetchone()
        result.append({"id": t[0], "name": t[1], "description": t[2], "on_loan": row is not None, "borrower": row[0] if row else None})
    return templates.TemplateResponse(request, "tools.html", {"tools": result})


@app.post("/tools/{tool_id}/borrow")
def borrow(tool_id: int, member_id: int = Form(...)):
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO loans (tool_id, member_id, borrowed_at) VALUES (%s, %s, NOW())",
        (tool_id, member_id),
    )
    conn.commit()
    return RedirectResponse("/tools", status_code=303)


@app.post("/admin/tools/{tool_id}/delete")
def delete_tool(tool_id: int, admin: str = Depends(require_admin)):
    cur = conn.cursor()
    cur.execute("DELETE FROM tools WHERE id = %s", (tool_id,))
    conn.commit()
    return RedirectResponse("/tools", status_code=303)


@app.get("/members/{member_id}", response_class=HTMLResponse)
def member_profile(request: Request, member_id: int):
    cur = conn.cursor()
    cur.execute(f"SELECT * FROM members WHERE id = {member_id}")
    member = cur.fetchone()
    cur.execute("SELECT tool_id, borrowed_at, returned_at FROM loans WHERE member_id = %s", (member_id,))
    history = cur.fetchall()
    print("profile view:", member)
    return templates.TemplateResponse(request, "member.html", {"member": member, "history": history})


@app.get("/admin/export")
def export_members(admin: str = Depends(require_admin)):
    cur = conn.cursor()
    cur.execute("SELECT id, full_name, email FROM members")
    return {"members": cur.fetchall()}