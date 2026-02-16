# Codebase Q&A with Proof

A production-ready web application that allows users to upload codebases (ZIP or GitHub) and ask natural language questions about the code. The system uses RAG (Retrieval Augmented Generation) with FAISS vector search and OpenAI's GPT models to provide accurate answers with source citations.

## 🎯 Features

- **Multiple Upload Methods**
  - Upload ZIP files containing code
  - Clone public GitHub repositories via URL

- **Intelligent Code Analysis**
  - Semantic search using OpenAI embeddings
  - Chunked code processing for efficient retrieval
  - Support for multiple languages: JS, TS, Python, Go, Java, Rust

- **Accurate Answers with Proof**
  - Natural language answers to code questions
  - Exact file paths and line numbers
  - Retrieved code snippets shown separately
  - Clickable file references in UI

- **Query History**
  - Saves last 10 Q&As to database
  - Click to view previous queries
  - Clear history functionality

- **System Status Monitoring**
  - Health check endpoint
  - Database connection status
  - LLM connection validation

## 📋 Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         Frontend (React)                     │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │  Upload  │  │  Query   │  │ Results  │  │ History  │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTP/REST API
┌────────────────────────┴────────────────────────────────────┐
│                    Backend (FastAPI)                         │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │   Upload     │  │    Query     │  │   History    │     │
│  │   Routes     │  │    Routes    │  │   Routes     │     │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘     │
│         │                  │                  │              │
│  ┌──────┴───────┐  ┌──────┴───────┐  ┌──────┴───────┐     │
│  │     File     │  │    Vector    │  │   Database   │     │
│  │  Processor   │  │    Store     │  │   (SQLite)   │     │
│  └──────────────┘  │   (FAISS)    │  └──────────────┘     │
│                    └──────┬───────┘                         │
│                           │                                  │
│                    ┌──────┴───────┐                         │
│                    │  LLM Service │                         │
│                    │   (OpenAI)   │                         │
│                    └──────────────┘                         │
└─────────────────────────────────────────────────────────────┘
```

## 🚀 Setup Instructions

### Prerequisites

- Python 3.9+
- Node.js 16+
- OpenAI API key

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create `.env` file from example:
```bash
cp ../.env.example .env
```

5. Edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=your_actual_api_key_here
```

6. Run the backend:
```bash
python main.py
```

Backend will run on `http://localhost:8000`

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Run the development server:
```bash
npm run dev
```

Frontend will run on `http://localhost:5173`

### Access the Application

Open your browser and navigate to: `http://localhost:5173`

## 🔧 Environment Variables

Required variables in `.env`:

| Variable | Description | Example |
|----------|-------------|---------|
| `OPENAI_API_KEY` | OpenAI API key | `sk-...` |
| `OPENAI_MODEL` | GPT model to use | `gpt-4o-mini` |
| `EMBEDDING_MODEL` | Embedding model | `text-embedding-3-small` |
| `DATABASE_URL` | SQLite database URL | `sqlite:///./codebase_qa.db` |
| `MAX_REPO_SIZE_MB` | Max repo size in MB | `5` |
| `CHUNK_SIZE_LINES` | Lines per chunk | `500` |
| `TOP_K_RESULTS` | Number of results to retrieve | `5` |

## 📦 Deployment

### Deploy to Render

#### Backend
1. Create new Web Service on Render
2. Connect your GitHub repository
3. Set root directory: `backend`
4. Build command: `pip install -r requirements.txt`
5. Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
6. Add environment variables from `.env.example`

#### Frontend
1. Create new Static Site on Render
2. Connect your GitHub repository
3. Set root directory: `frontend`
4. Build command: `npm install && npm run build`
5. Publish directory: `dist`
6. Add environment variable: `VITE_API_URL` pointing to backend URL

### Deploy to Railway

1. Create new project
2. Add backend service:
   - Deploy from GitHub
   - Root directory: `backend`
   - Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
3. Add frontend service:
   - Deploy from GitHub
   - Root directory: `frontend`
   - Build command: `npm install && npm run build`
   - Start command: `npm run preview -- --host 0.0.0.0 --port $PORT`
4. Add environment variables to backend service

### Deploy to Vercel (Frontend only)

```bash
cd frontend
npm install -g vercel
vercel
```

Deploy backend separately to Render/Railway and update API URL.

## 📝 What is Implemented

✅ **Core Features**
- ZIP file upload and processing
- GitHub repository cloning and processing
- File filtering (supported extensions only)
- Code chunking by line count
- OpenAI embeddings generation
- FAISS vector store creation and search
- LLM-based question answering with proof
- Source code citation with file paths and line numbers
- Query history (last 10)
- System status endpoint

✅ **Frontend**
- Clean minimal UI
- Upload via ZIP or GitHub URL
- Question input with examples
- Expandable source code snippets
- Clickable file references
- History section with timestamps
- Status page with health checks

✅ **Backend**
- Modular FastAPI structure
- Async/await throughout
- SQLite database with SQLAlchemy
- Error handling and logging
- CORS middleware
- File size and repo size limits

✅ **Documentation**
- Complete README
- AI usage notes
- Developer info
- Prompts used

## ❌ What is Not Implemented

- Token usage display (bonus feature)
- Keyword search fallback (bonus feature)
- Refactor suggestions (bonus feature)
- User authentication
- Multiple concurrent codebases per user
- Persistent storage beyond SQLite
- Rate limiting
- Caching layer
- Streaming responses
- Syntax highlighting in code snippets

## 🧪 Testing Locally

### Example Test Repository

Create a test repository in `test-repo/` with sample code:

```bash
cd test-repo
# See example-test-repo.zip in project root
```

Test questions:
- "Where is authentication handled?"
- "How are retries implemented?"
- "Where is database connection configured?"
- "How is error handling done?"

## 📚 API Documentation

Once running, visit: `http://localhost:8000/docs` for interactive API documentation.

### Key Endpoints

- `POST /api/upload/zip` - Upload ZIP file
- `POST /api/upload/github` - Clone GitHub repo
- `POST /api/query` - Ask question about code
- `GET /api/history` - Get query history
- `GET /api/status` - System status check

## 🔒 Security Notes

- Never commit `.env` file
- Keep API keys secure
- Use environment variables in production
- Enable CORS only for trusted origins
- Implement rate limiting in production
- Validate all user inputs
- Scan uploaded files for malware in production

## 🐛 Troubleshooting

**Backend won't start:**
- Check OpenAI API key is valid
- Ensure all dependencies installed
- Check port 8000 is not in use

**Upload fails:**
- Check file size < 5MB
- Ensure ZIP contains supported file types
- Check GitHub URL is public

**No results for query:**
- Ensure codebase uploaded successfully
- Try rephrasing question
- Check relevant code exists in uploaded files

**LLM errors:**
- Verify OpenAI API key
- Check API quota/billing
- Review backend logs

## 📄 License

MIT License - feel free to use for learning or commercial projects.

## 🤝 Contributing

This is a demonstration project. For production use, consider:
- Adding authentication
- Implementing user sessions
- Using PostgreSQL with pgvector
- Adding comprehensive tests
- Implementing CI/CD
- Adding monitoring and logging
- Rate limiting and caching

## 📧 Contact

For questions or issues, see ABOUTME.md for contact information.
