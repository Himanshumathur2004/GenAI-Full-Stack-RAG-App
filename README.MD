# GenAI Full-Stack RAG App

A powerful **Full-Stack Generative AI application** that implements **Retrieval-Augmented Generation (RAG)** to enable intelligent, context-aware chat over uploaded documents (PDFs). Built using **FastAPI**, **React**, and **LangChain**, this system supports secure authentication, chat history, and local LLM inference via **Ollama**.

This project is ideal for **document analysis, resume parsing, and knowledge-grounded AI interactions**, showcasing a production-style GenAI architecture.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![React](https://img.shields.io/badge/react-18.0+-61DAFB.svg)

---

## Features

- **Document Ingestion (RAG)**  
  Upload PDF documents (resumes, reports, research papers) and query them using natural language.

- **Context-Aware Intelligent Chat**  
  Uses local LLMs via **Ollama** to generate responses strictly grounded in retrieved document context.

- **Chat History Persistence**  
  Stores and retrieves user conversations using **MongoDB**.

- **Authentication & Security**  
  JWT-based authentication with secure password hashing (BCrypt) and cookie support.

- **Dual Interaction Mode**  
  - General chatbot when no document is uploaded  
  - Automatically switches to RAG mode when document context exists

- **Resume Analysis**  
  Specialized logic for resume parsing and interview question generation based on previous sessions.

![Authentication](https://github.com/Himanshumathur2004/GenAI-Full-Stack-RAG-App/blob/main/Screenshot%202026-01-26%20230655.jpg)

---

## Tech Stack

### Backend
- **Framework**: FastAPI (Python)
- **AI / ML**: LangChain, Ollama (DeepSeek / LLaMA models)
- **Vector Store**: FAISS
- **Database**: MongoDB (Atlas or Local)
- **Authentication**: JWT, BCrypt

### Frontend
- **Framework**: React.js
- **Styling**: CSS Modules / Custom CSS
- **API Client**: Axios

---

## Prerequisites

Ensure the following are installed before setup:

1. **Python 3.9+**
2. **Node.js & npm**
3. **Ollama** (for local LLM inference)  
   Install from: https://ollama.com  
   Pull the required model:
   ```bash
   ollama pull deepseek-r1:1.5b

![History and context](https://github.com/Himanshumathur2004/GenAI-Full-Stack-RAG-App/blob/main/Screenshot%202026-01-26%20230537.jpg)

