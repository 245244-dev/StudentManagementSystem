# Student Management System — SCAD Lab

## Requirements
- Python 3.10+
- Git
- A GitHub account
- Postman (desktop or web)

## Setup (Windows PowerShell)
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000 in a browser.

If PowerShell blocks activation, use Command Prompt:
```bat
.venv\Scripts\activate.bat
```

## Run tests
```powershell
python -m unittest discover -s tests -v
```

## API endpoints
- `GET /students` — list students
- `POST /students` — create: `{"name":"Ayesha","mark":88}`
- `PUT /students/1` — update: `{"name":"Ayesha Khan","mark":91}`
- `DELETE /students/1` — delete
- `GET /process?mode=sequential`
- `GET /process?mode=threaded`
- `GET /process?mode=asyncio`

Grades: A = 90–100, B = 80–89, C = 70–79, D = 60–69, F = 0–59.

Student records are stored in memory and reset when the server restarts. This is suitable for the lab demonstration, not permanent production storage.
