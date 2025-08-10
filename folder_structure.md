leadership-coding-platform/
│
├── backend/                        # FastAPI backend
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                 # FastAPI app entry point
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── users.py            # User registration/login APIs
│   │   │   ├── modules.py          # Business case modules APIs
│   │   │   ├── exercises.py        # Coding exercise APIs
│   │   │   └── progress.py         # Progress tracking APIs
│   │   └── utils/
│   │       ├── __init__.py
│   │       └── code_executor.py    # Safe code execution logic
│   └── requirements.txt
│
├── data/                           # File-based storage for MVP
│   ├── users.json                  # User data
│   ├── progress/                   # User progress files
│   └── modules/                    # Business case modules and exercises
│
├── frontend/                       # React.js frontend
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── App.js
│   │   └── index.js
│   └── package.json
│
└── requirement.md                  # Project requirements