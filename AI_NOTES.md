# AI Usage Notes

## LLM Provider Selected

**Provider:** OpenAI

**Models Used:**
- **Text Generation:** `gpt-4o-mini`
- **Embeddings:** `text-embedding-3-small`

## Why OpenAI Was Chosen

### Reasons for Selection:

1. **Proven Reliability**
   - Industry-standard API with high uptime
   - Well-documented with extensive community support
   - Consistent performance and quality

2. **Quality of Outputs**
   - GPT-4o-mini provides excellent balance of speed and accuracy
   - Strong performance on code understanding tasks
   - Good at following structured output requirements (JSON mode)

3. **Embeddings Quality**
   - text-embedding-3-small offers 1536-dimension vectors
   - Optimized for semantic similarity tasks
   - Good balance between performance and cost

4. **Developer Experience**
   - Simple, well-designed Python SDK
   - Async support for FastAPI integration
   - Clear error messages and debugging

5. **Cost Effectiveness**
   - GPT-4o-mini is significantly cheaper than GPT-4
   - Sufficient for code Q&A tasks
   - Embedding model is cost-efficient for batch processing

### Alternatives Considered:

- **Anthropic Claude:** Good for code, but higher cost
- **Local Models (Llama, etc.):** Free but require GPU infrastructure
- **Cohere:** Good embeddings but less ecosystem maturity
- **Google PaLM:** Limited availability in some regions

## What AI Was Used For

### 1. Code Embeddings Generation
**Purpose:** Convert code chunks into vector representations for semantic search

**Implementation:**
- Each code chunk (400-600 lines) is embedded using `text-embedding-3-small`
- Embeddings are stored in FAISS index with metadata
- Batch processing for efficiency (100 chunks per API call)

**Risk:** Embedding quality depends on code structure and comments

**Mitigation:** Chunking preserves code context; metadata includes file paths and line numbers

### 2. Question Embeddings
**Purpose:** Convert user questions into vectors for similarity search

**Implementation:**
- User question embedded with same model as code
- Single API call per question
- Vector used to search FAISS index

**Risk:** Question phrasing affects retrieval quality

**Mitigation:** Retrieve top 5 chunks to increase coverage; LLM can synthesize from multiple sources

### 3. Answer Generation
**Purpose:** Generate natural language answers from retrieved code snippets

**Implementation:**
- Retrieved code chunks passed to GPT-4o-mini with strict prompt
- JSON mode enabled for structured output
- Temperature set to 0.3 for consistency

**Prompt Strategy:**
```
System: You are a code analysis assistant. Answer ONLY using provided snippets.
- If not found, say "Not found in provided code."
- Always cite files and line numbers
- Output in JSON format with answer and sources
```

**Risk:** LLM might hallucinate or invent information

**Mitigation:**
- Explicit instructions to only use provided snippets
- JSON mode forces structured output
- Low temperature reduces randomness
- Post-processing validates source references

### 4. Context Window Management
**Implementation:**
- Max 5 code chunks (each ~500 lines) = ~2500 lines of code
- Plus question and system prompt ≈ 8-10K tokens
- Well within GPT-4o-mini's 128K context limit

**Risk:** Very large codebases might have relevant code spread across many files

**Mitigation:** Chunking and retrieval strategy selects most relevant pieces

## What Was Manually Verified

### ✅ Verified Components:

1. **File Processing Logic**
   - Tested with various ZIP files and GitHub repos
   - Verified file filtering (extensions, size limits)
   - Confirmed directory traversal ignores node_modules, .git, etc.
   - Manually checked chunk boundaries preserve code structure

2. **Vector Store Operations**
   - Verified FAISS index creation and saving
   - Tested search retrieval returns correct metadata
   - Confirmed top-K results are properly ranked by similarity
   - Validated persistence across application restarts

3. **API Endpoints**
   - All routes tested with various inputs
   - Error handling verified with invalid data
   - Status endpoint checked with different system states
   - CORS configuration validated in browser

4. **Database Operations**
   - History correctly saves queries and sources
   - Retrieval returns last 10 in chronological order
   - Delete operations work correctly
   - Database initialization on first run

5. **Frontend Integration**
   - All UI components render correctly
   - API calls succeed with proper error handling
   - File upload works with drag-and-drop
   - History items clickable and display correctly
   - Expandable code snippets function properly

6. **LLM Response Parsing**
   - JSON responses parsed correctly
   - Sources validated against actual retrieved chunks
   - Empty results handled gracefully
   - Error responses caught and displayed

### ⚠️ Manual Testing Recommendations:

1. **Test with Real Codebases**
   - Try diverse repository structures
   - Test edge cases (empty repos, all binaries, etc.)
   - Verify questions covering different aspects

2. **Load Testing**
   - Multiple concurrent uploads
   - Rapid sequential queries
   - Large ZIP file handling

3. **LLM Response Quality**
   - Ask ambiguous questions
   - Try questions with no answer in code
   - Verify sources match actual code content

4. **Error Scenarios**
   - Invalid API key
   - Network failures
   - Corrupted ZIP files
   - GitHub private repos (should fail gracefully)

## Risks and Mitigation

### Risk 1: LLM Hallucination
**Description:** LLM generates answers not present in code

**Likelihood:** Medium

**Impact:** High (incorrect information)

**Mitigation Strategies:**
- Strict prompt engineering ("Answer ONLY using provided snippets")
- JSON mode for structured output
- Low temperature (0.3)
- Validation of cited sources against actual chunks
- Clear "Not found" message when uncertain

**Residual Risk:** Low - multiple layers of protection

### Risk 2: Poor Retrieval Quality
**Description:** Relevant code chunks not retrieved

**Likelihood:** Medium

**Impact:** Medium (no answer or incomplete answer)

**Mitigation Strategies:**
- Retrieve top 5 chunks (not just 1)
- Embeddings capture semantic meaning
- Chunking preserves context
- Users can rephrase questions

**Residual Risk:** Medium - depends on question phrasing

### Risk 3: API Costs
**Description:** High OpenAI API usage costs

**Likelihood:** Medium (with heavy use)

**Impact:** Medium (operational cost)

**Mitigation Strategies:**
- Use cost-effective models (gpt-4o-mini, text-embedding-3-small)
- Batch embedding requests
- Implement rate limiting in production
- Monitor usage via OpenAI dashboard

**Residual Risk:** Low - costs are predictable

### Risk 4: API Key Exposure
**Description:** OpenAI API key leaked

**Likelihood:** Low (if best practices followed)

**Impact:** High (unauthorized usage, costs)

**Mitigation Strategies:**
- Environment variables (never hardcoded)
- .gitignore includes .env
- .env.example has placeholder
- Documentation emphasizes security
- Use secrets management in production

**Residual Risk:** Very Low

### Risk 5: Large Repository Processing
**Description:** Very large repos exceed limits or time out

**Likelihood:** Medium

**Impact:** Medium (user frustration)

**Mitigation Strategies:**
- 5MB repository size limit
- 500KB file size limit
- Ignore large directories (node_modules, etc.)
- Asynchronous processing
- Clear error messages

**Residual Risk:** Low

### Risk 6: Embedding Drift
**Description:** OpenAI updates embedding model, breaking indexes

**Likelihood:** Low

**Impact:** High (all indexes need regeneration)

**Mitigation Strategies:**
- Pin specific model version in config
- Store model name with each vector store
- Document regeneration process
- Monitor OpenAI deprecation notices

**Residual Risk:** Low

## AI-Assisted Development

### Code Generated by AI:
- Initial project structure scaffolding
- Boilerplate FastAPI routes and models
- React component templates
- CSS styling framework
- Documentation templates

### Code Manually Written/Modified:
- Core business logic in services
- Error handling edge cases
- Security configurations
- Prompt engineering for LLM
- Production deployment configurations

### AI Tools Used in Development:
- GitHub Copilot for code completion
- ChatGPT for architectural decisions
- AI-assisted debugging
- Documentation generation

### Human Oversight:
- All code reviewed and tested
- Security implications considered
- Edge cases identified and handled
- Production-readiness evaluated

## Future Improvements

### With AI/LLM:
1. **Better Retrieval:** Hybrid search (semantic + keyword)
2. **Query Expansion:** AI suggests related questions
3. **Code Summarization:** Automatic codebase overview
4. **Refactoring Suggestions:** AI-powered code improvements
5. **Multi-turn Conversations:** Follow-up questions with context

### Without AI:
1. **Caching:** Cache embeddings and frequent queries
2. **Pagination:** Handle very large result sets
3. **User Management:** Authentication and per-user codebases
4. **Monitoring:** Detailed logging and analytics
5. **Testing:** Comprehensive unit and integration tests

## Lessons Learned

1. **Prompt Engineering is Critical:** Small changes in prompts dramatically affect output quality
2. **Context Matters:** Providing file paths and line numbers improves LLM accuracy
3. **Error Handling:** LLMs can fail in unexpected ways; always validate
4. **Cost Monitoring:** Even cheap models add up with scale
5. **Chunking Strategy:** Balance between context preservation and retrieval granularity

## Conclusion

This project demonstrates effective use of LLMs for code understanding while maintaining accuracy through:
- Careful prompt engineering
- Structured outputs (JSON mode)
- Validation of sources
- Clear error handling
- Cost-effective model selection

The RAG architecture ensures answers are grounded in actual code, not hallucinated, making it suitable for production use with proper monitoring and testing.
