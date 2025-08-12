# 🚀 My FastAPI Backend Project

This is a **Vibeme** backend project built with [FastAPI](https://fastapi.tiangolo.com/) — a modern, fast (high-performance) web framework for building APIs with Python 3.7+.

---

## 📦 Features

- FastAPI for API routing
- Uvicorn for ASGI server
- Auto-reload for development
- Automatic interactive API documentation
- Easy-to-use and testable code structure

---

## 🛠️ Requirements

Make sure you have Python 3.7+ installed. Then, install dependencies:

```bash
pip install -r requirements.txt
```


### ▶ Running the Server

To start the development server with auto-reload:

```bash
uvicorn main:app --reload
```

### 📄 API Documentation

FastAPI automatically provides interactive API documentation out of the box:

Swagger UI – Browse and test your endpoints interactively:
👉 http://localhost:8000/docs

ReDoc – An alternative documentation style:
👉 http://localhost:8000/redoc

These docs are generated from your path operations, request/response models, and type hints.
