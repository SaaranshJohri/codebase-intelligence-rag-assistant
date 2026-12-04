# Codebase Intelligence RAG Assistant

An AI-powered codebase understanding assistant that allows developers to interact with their GitHub repositories using natural language.

## Features

- Clone and ingest public GitHub repositories
- Scan and extract source code files
- Parse Python code using Tree-sitter
- Extract classes, functions, methods, and imports
- Generate semantic embeddings using BGE
- Store and retrieve code chunks using Qdrant
- Answer natural-language questions using Google's Gemini API
- Retrieve relevant code context for repository-specific answers

## Tech Stack

- **Language:** Python
- **Code Parsing:** Tree-sitter
- **Embeddings:** Sentence Transformers (BAAI/bge-small-en-v1.5)
- **Vector Database:** Qdrant
- **LLM:** Google Gemini API
- **Repository Ingestion:** GitPython

## Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd "Codebase Intelligence"
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

### 5. Run the application

```bash
python -m app.main
```

Enter a public GitHub repository URL when prompted and start asking questions about its codebase.

## Future Improvements

- Streamlit-based chat interface
- Support for additional programming languages
- Improved repository-level context retrieval
