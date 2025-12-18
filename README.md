# FastAPI CRUD Application

This project is a simple FastAPI-based CRUD (Create, Read, Update, Delete) application.
It demonstrates REST API fundamentals, request validation using Pydantic, and proper
HTTP status codes and error handling.

---

## 🚀 Features
- Create item
- Get all items
- Get item by ID
- Update item (PUT)
- Partial update (PATCH)
- Delete item
- Swagger & ReDoc API documentation

---

## 🛠️ Tech Stack
- Python
- FastAPI
- Uvicorn
- Pydantic

---

## 📁 Project Structure
fastapi-crud-app/
│
├── main.py
├── requirements.txt
└── README.md


---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository
git clone <your-repo-url>
cd fastapi-crud-app

2️⃣ (Optional) Create virtual environment
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows

3️⃣ Install dependencies
pip install -r requirements.txt

▶️ Run the Application
uvicorn main:app --reload --port 8055

🌐 API Documentation
Once the server is running, open:
Swagger UI:
http://127.0.0.1:8055/docs

ReDoc:
http://127.0.0.1:8055/redoc
