# Project Structure

Complete folder and file structure for the Codebase Q&A application.

```
Aggroso/
│
├── backend/                          # Python FastAPI backend
│   ├── app/
│   │   ├── __init__.py
│   │   ├── core/                     # Core functionality
│   │   │   ├── __init__.py
│   │   │   ├── config.py             # Settings and configuration
│   │   │   └── database.py           # Database models and session
│   │   │
│   │   ├── models/                   # Pydantic models
│   │   │   ├── __init__.py
│   │   │   └── schemas.py            # API request/response schemas
│   │   │
│   │   ├── routes/                   # API endpoints
│   │   │   ├── __init__.py
│   │   │   ├── upload.py             # ZIP/GitHub upload routes
│   │   │   ├── query.py              # Query processing routes
│   │   │   ├── history.py            # History management routes
│   │   │   └── status.py             # Health check routes
│   │   │
│   │   └── services/                 # Business logic
│   │       ├── __init__.py
│   │       ├── file_processor.py     # File extraction and chunking
│   │       ├── github_service.py     # GitHub cloning
│   │       ├── vector_store.py       # FAISS vector operations
│   │       └── llm_service.py        # OpenAI integration
│   │
│   ├── main.py                       # FastAPI application entry
│   ├── requirements.txt              # Python dependencies
│   └── Dockerfile                    # Container configuration
│
├── frontend/                         # React + Vite frontend
│   ├── src/
│   │   ├── components/               # React components
│   │   │   ├── HomePage.jsx          # Main page container
│   │   │   ├── Header.jsx            # Header component
│   │   │   ├── UploadSection.jsx     # Upload UI
│   │   │   ├── QuerySection.jsx      # Question input
│   │   │   ├── ResultsSection.jsx    # Answer display
│   │   │   ├── HistorySection.jsx    # Query history
│   │   │   └── StatusPage.jsx        # System status page
│   │   │
│   │   ├── App.jsx                   # Root component
│   │   ├── main.jsx                  # React entry point
│   │   ├── api.js                    # API client functions
│   │   └── index.css                 # Global styles
│   │
│   ├── index.html                    # HTML template
│   ├── vite.config.js                # Vite configuration
│   └── package.json                  # Node dependencies
│
├── test-repo/                        # Example test codebase
│   ├── auth.py                       # Authentication example
│   ├── database.py                   # Database connection example
│   ├── http_client.py                # HTTP client example
│   ├── error_handling.py             # Error handling example
│   ├── AuthForm.jsx                  # React component example
│   └── README.md                     # Test repo documentation
│
├── data/                             # Runtime data (gitignored)
│   └── faiss_index/                  # Vector store indexes
│       └── {codebase_id}/
│           ├── index.faiss
│           └── metadata.pkl
│
├── temp/                             # Temporary files (gitignored)
├── uploads/                          # Upload staging (gitignored)
│
├── .env                              # Environment variables (gitignored)
├── .env.example                      # Environment template
├── .gitignore                        # Git ignore rules
├── docker-compose.yml                # Docker Compose configuration
│
├── README.md                         # Main documentation
├── QUICKSTART.md                     # Quick setup guide
├── DEPLOYMENT.md                     # Deployment instructions
├── AI_NOTES.md                       # AI usage documentation
├── ABOUTME.md                        # Developer information
├── PROMPTS_USED.md                   # Development prompts
└── PROJECT_STRUCTURE.md              # This file
```

## File Descriptions

### Backend Core Files

- **main.py**: FastAPI application initialization with lifespan management, CORS, and route registration
- **config.py**: Pydantic settings for environment variables and configuration
- **database.py**: SQLAlchemy models (QueryHistory, CodebaseMetadata) and async session management

### Backend Services

- **file_processor.py**: ZIP extraction, file filtering, code chunking logic
- **github_service.py**: Git repository cloning and processing
- **vector_store.py**: FAISS index creation, persistence, and similarity search
- **llm_service.py**: OpenAI embeddings and chat completions with strict prompting

### Backend Routes

- **upload.py**: POST /api/upload/zip and POST /api/upload/github endpoints
- **query.py**: POST /api/query for question answering
- **history.py**: GET /api/history, DELETE /api/history endpoints
- **status.py**: GET /api/status for health checks

### Frontend Components

- **App.jsx**: Main application with page routing
- **HomePage.jsx**: Container managing all home page sections with state
- **UploadSection.jsx**: Dual upload UI (ZIP and GitHub)
- **QuerySection.jsx**: Question input with example questions
- **ResultsSection.jsx**: Answer display with expandable code sources
- **HistorySection.jsx**: Clickable history of past queries
- **StatusPage.jsx**: System health dashboard

### Configuration Files

- **.env.example**: Template with all required environment variables
- **requirements.txt**: Python package dependencies
- **package.json**: Node.js dependencies and scripts
- **vite.config.js**: Vite dev server and proxy configuration
- **Dockerfile**: Backend containerization
- **docker-compose.yml**: Multi-container orchestration

### Documentation Files

- **README.md**: Comprehensive project documentation with setup, deployment, API docs
- **QUICKSTART.md**: 5-minute setup guide for quick testing
- **DEPLOYMENT.md**: Detailed deployment instructions for Render, Railway, Vercel
- **AI_NOTES.md**: AI/LLM usage, risks, mitigation, and verification notes
- **ABOUTME.md**: Developer profile template
- **PROMPTS_USED.md**: All prompts used during development

## Key Design Decisions

### Backend Architecture

- **Modular Structure**: Separation of routes, services, core, and models
- **Async Throughout**: All I/O operations use async/await
- **Dependency Injection**: FastAPI's dependency system for database sessions
- **Error Handling**: Custom exception types and global error handler

### Frontend Architecture

- **Component-Based**: Reusable React components with clear responsibilities
- **State Management**: Local state in parent component (HomePage)
- **API Layer**: Centralized API client (api.js) for all backend communication
- **CSS Custom Properties**: Centralized theming with CSS variables

### Data Flow

```
User Upload → File Processing → Chunking → Embeddings → FAISS Index
                                                             ↓
User Question → Embedding → Vector Search → Top K Chunks → LLM → Answer
                                                             ↓
                                                         Database
```

### File Processing Pipeline

```
ZIP/GitHub → Extract → Filter Files → Chunk by Lines → Metadata Tracking
              ↓
        Ignore Patterns
        Size Validation
        Extension Check
```

### Vector Search Pipeline

```
Question → Embedding → FAISS Search → Top 5 Chunks → Context Assembly → LLM
```

## Runtime Directories

### Created on First Run

- `data/`: Stores FAISS indexes and metadata
- `temp/`: Temporary extraction and cloning
- `uploads/`: Staging for uploaded files
- `codebase_qa.db`: SQLite database file

### Per-Codebase Storage

Each processed codebase gets:
- `data/faiss_index/{codebase_id}/index.faiss`: FAISS vector index
- `data/faiss_index/{codebase_id}/metadata.pkl`: Chunk metadata
- Database entry in `codebase_metadata` table

## Environment Variables Required

```
OPENAI_API_KEY          # Required: OpenAI API key
OPENAI_MODEL            # Optional: default gpt-4o-mini
EMBEDDING_MODEL         # Optional: default text-embedding-3-small
DATABASE_URL            # Optional: default SQLite
MAX_REPO_SIZE_MB        # Optional: default 5
CHUNK_SIZE_LINES        # Optional: default 500
TOP_K_RESULTS           # Optional: default 5
CORS_ORIGINS            # Optional: default localhost:5173
```

## Dependencies

### Python (Backend)
- fastapi: Web framework
- uvicorn: ASGI server
- openai: LLM and embeddings
- faiss-cpu: Vector similarity search
- sqlalchemy: Database ORM
- aiosqlite: Async SQLite driver
- GitPython: Git repository cloning
- python-dotenv: Environment variables

### JavaScript (Frontend)
- react: UI library
- vite: Build tool and dev server
- axios: HTTP client

## Development Workflow

1. Backend runs on port 8000
2. Frontend runs on port 5173
3. Vite proxies `/api/*` requests to backend
4. Hot module replacement for frontend changes
5. FastAPI auto-reload for backend changes

## Production Considerations

- Replace SQLite with PostgreSQL
- Use managed vector database (Pinecone, Weaviate)
- Add authentication and user sessions
- Implement rate limiting
- Add comprehensive logging and monitoring
- Use environment-specific configurations
- Enable HTTPS
- Set up CI/CD pipeline

## Testing

### Manual Testing Checklist

- [ ] Upload valid ZIP file
- [ ] Upload oversized file (should reject)
- [ ] Clone GitHub repository
- [ ] Query with results
- [ ] Query with no matches
- [ ] View history
- [ ] Clear history
- [ ] Check status page
- [ ] Test error handling

### Test Data

Use `test-repo/` directory:
- Contains 5 example files
- Covers multiple languages (Python, JavaScript)
- Includes common patterns (auth, database, HTTP, errors)
- Good for testing all features

## Monitoring Points

- Backend health: `/api/status`
- Database queries: SQLAlchemy logs
- LLM calls: OpenAI dashboard
- Vector search: FAISS search times
- Request/response: FastAPI logs

---

*This structure follows best practices for full-stack Python/React applications with clear separation of concerns and production-ready architecture.*
