# Phase-III AI-Powered Todo Chatbot

This repository contains the **Phase-III Hackathon** submission: an AI-powered Todo Chatbot using **RAG + OpenAI SDK + FastAPI**. The chatbot can summarize, add, and delete todos, and answer user questions intelligently using context retrieval.

---

## 🗂 Project Structure

```
backend/
├── main.py                    # FastAPI app entry point with /chat endpoint
├── requirements.txt           # Python dependencies
├── app/
│   ├── main.py               # Full Todo API with auth & CRUD endpoints
│   ├── models.py             # SQLModel data models
│   ├── database.py           # Database connection
│   ├── auth.py               # JWT authentication
│   └── storage.py            # Storage utilities
└── ai/
    ├── __init__.py
    ├── openai_client.py      # OpenAI client with lazy initialization
    ├── agent.py              # AI agent logic with error handling
    ├── chat.py               # Chat message handler
    ├── rag.py                # Retrieval-Augmented Generation (embeddings)
    └── tools.py              # API tools (CRUD operations for todos)
```

---

## ⚙️ Setup Instructions

### 1. **Clone the repository**:

```bash
git clone https://github.com/mihassan-97/hackathon-todo-phase3.git
cd hackathon-todo-phase3/backend
```

### 2. **Create and activate virtual environment**:

```bash
# Create virtual environment
python -m venv venv
```

**Activate the virtual environment:**

```bash
# Windows (PowerShell/cmd)
venv\Scripts\activate

# Windows (Git Bash)
source venv/Scripts/activate

# macOS/Linux
source venv/bin/activate
```

### 3. **Install dependencies**:

```bash
pip install -r requirements.txt
```

### 4. **Configure environment variables**:

Create a `.env` file in the `backend/` directory:

```env
OPENAI_API_KEY=sk-your-openai-api-key-here
```

### 5. **Run the server**:

```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

---

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

**Key packages:**
- `fastapi` - Web framework
- `uvicorn` - ASGI server
- `openai` - OpenAI API client
- `python-dotenv` - Environment variables
- `numpy` - Numerical computations for RAG
- `requests` - HTTP client for internal API calls
- `sqlmodel` - SQL ORM

### 2. Set Environment Variables

Create a `.env` file in the `backend/` directory:

```env
OPENAI_API_KEY=sk-your-api-key-here
```

### 3. Run the Server

```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

---

## 💬 AI Chatbot API

### `/chat` Endpoint

**POST** `http://localhost:8000/chat`

#### Request
```json
{
  "message": "Summarize my todos"
}
```

#### Response
```json
{
  "reply": "You have 3 todos: Buy groceries, Finish project, Call mom"
}
```

### Chat Commands

- **Summarize**: `"Summarize my todos"` - Get an overview of all todos
- **Add**: `"add Buy milk"` - Create a new todo
- **Delete**: `"delete 1"` - Delete todo by ID
- **Ask**: `"What should I prioritize?"` - Get AI-powered suggestions

---

## 🧠 How It Works

### 1. **Retrieval-Augmented Generation (RAG)**
- User message is converted to embeddings using `text-embedding-3-small`
- Embeddings are compared with existing todos using cosine similarity
- Top 3 most relevant todos are retrieved as context

### 2. **AI Agent Processing**
- Retrieved todos are provided as system context
- User message is sent to GPT-4 mini model
- Agent processes the response and performs actions (add/delete)

### 3. **Error Handling**
- Gracefully handles missing API keys
- Returns user-friendly error messages
- Continues operation even if database is unavailable

---

## 📋 Full Todo API Endpoints

(From `app/main.py`)

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login and get JWT token

### Tasks (CRUD)
- `GET /tasks` - Get all tasks
- `POST /tasks` - Create new task
- `GET /tasks/{id}` - Get specific task
- `PUT /tasks/{id}` - Update task
- `DELETE /tasks/{id}` - Delete task

### Users
- `GET /users/me` - Get current user
- `PUT /users/me` - Update current user

---

## 🔧 Configuration

### OpenAI Models
- **Chat Model**: `gpt-4.1-mini` - Fast and cost-effective
- **Embedding Model**: `text-embedding-3-small` - Quick embeddings

Edit in [openai_client.py](ai/openai_client.py):
```python
CHAT_MODEL = "gpt-4.1-mini"
EMBED_MODEL = "text-embedding-3-small"
```

---

## 📝 Notes

- The chatbot runs without requiring a database connection
- If todos endpoint is unavailable, it defaults to an empty list
- All API calls include error handling for robustness
- The lazy client initialization ensures the server starts even without an API key

---

## 🚀 Deployment

For production, make sure to:
1. Set `OPENAI_API_KEY` environment variable securely
2. Use a production ASGI server (e.g., Gunicorn with Uvicorn workers)
3. Enable HTTPS
4. Set up proper logging and monitoring


{
  "id": 1,
  "title": "Buy groceries",
  "completed": false
}
```

### Get All Tasks
```json
GET /tasks

Response (200):
[
  {
    "id": 1,
    "title": "Buy groceries",
    "completed": false
  }
]
```

### Update Task
```json
PUT /tasks/1
{
  "title": "Buy groceries and cook",
  "completed": true
}

Response (200):
{
  "id": 1,
  "title": "Buy groceries and cook",
  "completed": true
}
```

### Delete Task
```json
DELETE /tasks/1

Response (204): No Content
```

## Architecture

- **In-memory Storage**: Tasks are stored in a Python dictionary
- **CORS Enabled**: Allows frontend to communicate with backend
- **Pydantic Models**: Type validation for requests/responses
- **FastAPI**: Modern async Python web framework
