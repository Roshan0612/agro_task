# Prompts Used During Development

This document contains all prompts used during the development of this Codebase Q&A application. API responses are not included to keep the document concise.

## Project Planning Prompts

### Initial Project Specification
```
Build a production-ready web application for Codebase Q&A with the following specifications:
- Accept ZIP uploads or GitHub URLs
- Process code files and create embeddings
- Allow users to ask questions about the code
- Use RAG with FAISS and OpenAI
- Return answers with exact file paths and line numbers
- Show history of last 10 Q&As
- Include status endpoint
- Tech stack: Python FastAPI backend, React frontend
```

### Architecture Design
```
Design a modular backend architecture for a code Q&A system with:
- File processing service (ZIP and GitHub)
- Vector store with FAISS
- LLM integration with OpenAI
- Database for history (SQLite)
- RESTful API routes
- Error handling and logging
```

## Backend Development Prompts

### FastAPI Application Setup
```
Create a FastAPI application with:
- Async/await support
- CORS middleware
- Environment configuration using pydantic-settings
- Database initialization on startup
- Proper logging configuration
- Global exception handler
```

### File Processing Service
```
Implement a file processor that:
- Extracts ZIP files safely
- Clones GitHub repositories
- Filters files by extension (.js, .ts, .py, .go, .java, .rs)
- Ignores directories (node_modules, .git, dist, build)
- Chunks files by line count (400-600 lines)
- Preserves metadata (file_path, start_line, end_line)
- Validates repository size (max 5MB)
```

### Vector Store Implementation
```
Create a FAISS vector store service that:
- Initializes FAISS index with L2 distance
- Stores embeddings with metadata
- Saves index and metadata to disk
- Loads persisted index
- Searches for top-K similar vectors
- Returns metadata with search results
```

### OpenAI Integration
```
Implement LLM service with OpenAI that:
- Creates embeddings using text-embedding-3-small
- Batches embedding requests (100 per call)
- Generates answers using gpt-4o-mini
- Uses JSON mode for structured output
- Implements strict prompt to avoid hallucination
- Validates response format
- Tests LLM connection for health check
```

### LLM Prompt Engineering
```
Create a system prompt for GPT that:
- Instructs to answer ONLY from provided snippets
- Returns "Not found in provided code." if not found
- Always cites file paths and line numbers
- Outputs in JSON format: {answer: string, sources: [{file_path, start_line, end_line, snippet}]}
- Does not invent or assume information
- Quotes relevant code sections
```

### Database Models
```
Create SQLAlchemy models for:
1. QueryHistory table:
   - id (primary key)
   - question (text)
   - answer (text)
   - sources (JSON string)
   - timestamp (datetime)
   - codebase_id (string, nullable)

2. CodebaseMetadata table:
   - id (primary key)
   - codebase_id (unique)
   - source_type (zip or github)
   - source_url
   - file_count
   - total_chunks
   - created_at

Use async SQLAlchemy with aiosqlite for SQLite.
```

### API Routes
```
Create FastAPI routes for:
1. POST /api/upload/zip - Upload ZIP file
2. POST /api/upload/github - Clone GitHub repo
3. POST /api/query - Ask question
4. GET /api/history?limit=10 - Get query history
5. DELETE /api/history - Clear all history
6. GET /api/status - Health check

Include proper error handling, validation, and response models.
```

## Frontend Development Prompts

### React Application Setup
```
Create a React application with Vite that:
- Uses functional components with hooks
- Has clean, minimal UI design
- Includes routing for home and status pages
- Implements API calls with axios
- Has proper error handling and loading states
- Uses modern CSS with custom properties
```

### Upload Component
```
Create an upload section component with:
- File input for ZIP upload
- Text input for GitHub URL
- Validation for file types and URL format
- Loading states during upload
- Success/error message display
- Disabled state while processing
```

### Query Component
```
Create a query section component with:
- Text input for questions
- Submit button
- Example questions that can be clicked
- Loading state while processing
- Disabled state when no codebase uploaded
```

### Results Display
```
Create results section component with:
- Answer display in highlighted box
- List of source code references
- Expandable code snippets
- File path and line number display
- Syntax highlighting (optional)
- Copy to clipboard functionality (optional)
```

### History Component
```
Create history section component with:
- List of last 10 queries
- Clickable items to view past results
- Timestamp display
- Source count display
- Clear history button
- Empty state message
```

### Status Page
```
Create status page component that:
- Displays backend, database, and LLM status
- Shows OK/ERROR badges with colors
- Displays additional details
- Has loading state
- Includes back to home link
- Refreshes status on load
```

### CSS Styling
```
Create CSS with:
- Modern, clean design
- CSS custom properties for theming
- Responsive layout
- Card-based sections
- Professional color scheme (blues and grays)
- Hover effects
- Loading spinner animation
- Status badges
- Mobile-responsive (media queries)
```

## Documentation Prompts

### README Creation
```
Create comprehensive README.md with:
- Project overview and features
- ASCII architecture diagram
- Setup instructions (backend and frontend)
- Environment variables documentation
- Deployment instructions (Render, Railway, Vercel)
- API documentation
- Troubleshooting guide
- What is implemented vs not implemented
- Testing instructions
```

### AI Notes Documentation
```
Create AI_NOTES.md documenting:
- Which LLM provider used and why
- Models chosen and reasoning
- What AI was used for (embeddings, generation)
- Risks and mitigation strategies
- Manual verification steps
- Lessons learned
- Future improvements
```

### About Me Template
```
Create ABOUTME.md template with:
- Professional summary
- Skills and expertise
- Project portfolio section
- Experience timeline
- Education and certifications
- Contact information placeholders
- Availability status
```

### Prompts Documentation
```
Create PROMPTS_USED.md documenting:
- All prompts used during development
- Organized by category (planning, backend, frontend, docs)
- Without including AI responses
- In markdown format with code blocks
```

## Testing Prompts

### API Testing
```
How to test the following scenarios:
- Upload valid ZIP file
- Upload oversized ZIP file
- Invalid ZIP file
- Valid GitHub URL
- Invalid GitHub URL
- Private GitHub repo
- Query with no codebase
- Empty question
- Valid query with results
- Query with no matching code
```

### Error Handling
```
Implement error handling for:
- Invalid file types
- Network failures
- OpenAI API errors
- Database connection errors
- File system errors
- Large files exceeding limits
- Corrupted ZIP files
- Git clone failures
```

## Deployment Prompts

### Dockerfile Creation
```
Create Dockerfile for backend:
- Based on Python 3.9-slim
- Install system dependencies
- Copy requirements.txt and install
- Copy application code
- Expose port 8000
- Run with uvicorn
- Include healthcheck
```

### Environment Configuration
```
Create .env.example with:
- All required environment variables
- Placeholder values (not real keys)
- Comments explaining each variable
- Safe defaults where applicable
```

### Deployment Documentation
```
Document deployment steps for:
1. Render (backend and frontend separately)
2. Railway (full-stack)
3. Vercel (frontend only)

Include:
- Service configuration
- Environment variables setup
- Build and start commands
- Domain configuration
```

## Code Quality Prompts

### Code Review Checklist
```
Review code for:
- Proper error handling in all functions
- Async/await used correctly
- Database sessions closed properly
- File cleanup in try/finally blocks
- Input validation on all endpoints
- Logging at appropriate levels
- Type hints in Python code
- PropTypes or TypeScript in frontend
- No hardcoded secrets
- Proper CORS configuration
```

### Security Checklist
```
Security considerations:
- Environment variables for secrets
- .gitignore includes .env
- Input validation and sanitization
- File size limits enforced
- SQL injection prevention (using ORM)
- XSS prevention in frontend
- CORS properly configured
- Rate limiting (documented for future)
```

## Optimization Prompts

### Performance Optimization
```
Optimize for:
- Batch embedding creation (100 per request)
- Async file processing
- Efficient vector search with FAISS
- Database query optimization
- Frontend lazy loading
- Minimized API calls
- Proper caching headers
```

### Cost Optimization
```
Reduce costs by:
- Using gpt-4o-mini instead of gpt-4
- Using text-embedding-3-small
- Batching embedding requests
- Limiting context size to LLM
- Implementing rate limiting
- Caching frequently asked questions
```

## Notes

- All prompts are paraphrased and generalized
- Actual development involved iterative refinement
- Some prompts were broken into smaller tasks
- Code was manually reviewed and modified
- Testing and debugging done manually
- Security and production considerations added by developer

## Tools Used

- **AI Assistant:** Claude/GPT for code generation and guidance
- **IDE:** VS Code with Copilot
- **Documentation:** AI-assisted but manually verified
- **Debugging:** Manual debugging with Python debugger and browser DevTools
- **Testing:** Manual testing of all features

---

*This document is maintained for transparency and learning purposes.*
