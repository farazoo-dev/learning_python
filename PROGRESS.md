# Learning Progress: Python Backend + AI

Goal: build an **AI Document Assistant** (upload a PDF, ask questions about it).
Method for every topic: the problem first, then one idea at a time, then small code, then explain it back, then practice, then push to GitHub.
Tick a box only when you can explain it in your own words.

---

## Phase 1: Python fundamentals

### Done (Days 1-10)
- [x] Variables, `input`, `int()`, math
- [x] `if / elif / else`, loops (`for`, `while`, `break`)
- [x] Lists, tuples, sets, dictionaries
- [x] Functions, `return`, default arguments
- [x] Strings and string methods
- [x] Files (`w`, `a`, `r`), `with open`
- [x] `try / except`, `raise`
- [x] JSON (`dump`, `load`)
- [x] Modules, `import`, `from ... import`, `if __name__ == "__main__"`
- [x] Classes, objects, `__init__`, `self`, methods
- [x] Inheritance, `super()`
- [x] List comprehensions, `sorted`, `key=`, `remove`, `pop`
- [x] Dates (`datetime`)
- [x] Nested data (dictionaries and lists inside each other)
- [x] `pip` and `requests`
- [x] Git: branches, commits, pull requests
- [x] Projects: Guessing Game, Student System, Expense Tracker

### Session 11: finish the basics
- [ ] Logical operators: `and`, `or`, `not`
- [ ] `continue`
- [ ] `None`
- [ ] Scope (local vs global)
- [ ] `else` and `finally` in `try`
- [ ] Dictionary comprehensions

### Session 12: project tools
- [ ] Packages (folders with `__init__.py`)
- [ ] Virtual environments (`venv`)
- [ ] Type hints (`def add(a: int) -> int`)
- [ ] Debugging (VS Code debugger) and the `logging` module

### Session 13: OOP pillars
- [ ] Encapsulation
- [ ] Abstraction
- [ ] Polymorphism
- [ ] Review quiz and a small project using all three

---

## Phase 2: Backend with FastAPI
- [ ] HTTP: methods, status codes, headers, JSON
- [ ] First FastAPI app, run with Uvicorn
- [ ] GET, POST, PUT, PATCH, DELETE endpoints
- [ ] Path and query parameters
- [ ] Request bodies and Pydantic validation
- [ ] `APIRouter` (organizing endpoints)
- [ ] `async` / `await`
- [ ] Auto docs at `/docs`
- [ ] First tests with `pytest`
- [ ] Pagination and correct status codes
- [ ] CORS (needed only when a frontend connects)
- [ ] Mini project: Products API (in-memory)

## Phase 3: Database and authentication
- [ ] SQL basics (tables, keys, joins, CRUD), practised on SQLite first
- [ ] PostgreSQL
- [ ] SQLAlchemy (models, sessions, transactions)
- [ ] Environment variables and `.env` (never commit secrets)
- [ ] FastAPI `Depends` (dependency injection)
- [ ] Password hashing
- [ ] Login, JWT, protected routes
- [ ] Migrations (Alembic)
- [ ] Mini project: Users + Tasks API with login

## Side track: DSA (20-30 minutes a day, after Phase 3)
- [ ] Big-O basics
- [ ] Stacks and queues
- [ ] Searching and sorting
- [ ] Hash maps (how dictionaries work)
- [ ] Trees and graphs (basics)

## Phase 4: AI in the backend
- [ ] What an LLM and an AI API are
- [ ] API key safety
- [ ] `POST /chat` endpoint calling an AI model
- [ ] Prompts: system and user messages
- [ ] Error handling: timeouts, rate limits
- [ ] Tokens and cost
- [ ] Streaming responses

## Phase 5: RAG and documents
- [ ] RAG vs a normal AI call
- [ ] PDF upload and text extraction
- [ ] Chunking
- [ ] Embeddings and vector search
- [ ] Retrieval + grounded answers
- [ ] Background tasks for slow processing
- [ ] Limits: wrong answers, privacy, permissions

## Phase 6: Final project and deployment
- [ ] AI Document Assistant (signup, login, upload, chat, history)
- [ ] Each user sees only their own documents
- [ ] Tests for success and failure cases
- [ ] Docker basics (if the company uses it)
- [ ] Deployment
- [ ] README with setup steps
- [ ] Be able to explain the full request flow out loud

---

## Frontend (optional, since you build websites with AI help)
- [ ] Connect one of your existing sites to the FastAPI backend
- [ ] Learn enough React to read and debug the code you generate

---

## Session log
| Session | Date | Topics | Notes |
|---|---|---|---|
| 1-10 | Dec 2026 | Phase 1 "Done" list above | Quiz taken |
| 11 | | | |
