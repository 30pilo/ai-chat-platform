AI Chat Platform (FastAPI + Ollama + Fullstack)

AI-powered fullstack chat application built with FastAPI and a React frontend.
Users can create chats and interact with an AI assistant (Ollama / LLM integration).

---

Features

* JWT Authentication (Login / Register)
* Create multiple chat sessions
* Real-time AI chat (Ollama / LLM)
* Chat history stored in database
* Simple user memory (remembers name)
* Fullstack architecture (React + FastAPI)

---

Tech Stack

* Backend: FastAPI
* Frontend: React (Vite)
* Database: SQLite / PostgreSQL
* ORM: SQLAlchemy
* AI: Ollama (Llama3)
* Auth: JWT

---

Architecture
Frontend (React)
→ FastAPI Backend
→ Service Layer (AI logic)
→ Ollama LLM
→ Database (Users / Chats / Messages)

---

Project Structure
backend/
app/
models/
routers/
services/
crud/
db/

frontend/
src/

---

How to Run

Backend:
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload

Frontend:
cd frontend
npm install
npm run dev

---

API Endpoints

Chats:
POST /chats
GET /chats

Messages:
POST /chats/{chat_id}/messages
GET /chats/{chat_id}/messages

---

AI Feature
The AI uses Ollama (Llama3) to generate responses locally.
It also stores simple user memory (e.g. name recognition).

---

Goal
This project demonstrates:

* Fullstack development skills
* API design
* Database modeling
* AI integration
* Real-world app structure
