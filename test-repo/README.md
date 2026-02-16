# Test Repository - Example Codebase

This is an example codebase for testing the Codebase Q&A application. It contains sample code files with common patterns like authentication, database connections, HTTP clients, and error handling.

## Files Included

### Python Files

1. **auth.py**
   - JWT token authentication
   - Password hashing with bcrypt
   - Token verification

2. **database.py**
   - PostgreSQL connection management
   - Connection pooling
   - Retry logic with exponential backoff
   - Query execution with automatic connection handling

3. **http_client.py**
   - HTTP client with retry logic
   - Exponential backoff
   - Configurable timeout and retry strategy

4. **error_handling.py**
   - Custom exception classes
   - Error handling decorator
   - Centralized error handling
   - Logging utilities

### JavaScript Files

1. **AuthForm.jsx**
   - React authentication form component
   - Login and registration handling
   - Form validation
   - API integration

## Example Questions to Ask

When using this test repository with the Codebase Q&A application, try asking:

1. **About Authentication:**
   - "Where is authentication handled?"
   - "How are JWT tokens created?"
   - "How is password hashing implemented?"

2. **About Database:**
   - "Where is database connection configured?"
   - "How are database connection retries implemented?"
   - "What is the retry strategy for database connections?"

3. **About HTTP Client:**
   - "How are HTTP retries implemented?"
   - "What is the timeout configuration for HTTP requests?"
   - "How does the backoff strategy work?"

4. **About Error Handling:**
   - "How is error handling done?"
   - "What custom exceptions are defined?"
   - "How are errors logged?"

5. **About React Components:**
   - "Where is form validation implemented?"
   - "How is the auth form structured?"
   - "How are API calls made in the frontend?"

## Usage

### Option 1: Upload as ZIP

1. Zip this directory:
   ```bash
   zip -r test-repo.zip test-repo/
   ```

2. Upload the ZIP file through the Codebase Q&A interface

### Option 2: GitHub Repository

If you create a GitHub repository with these files:

1. Push this directory to GitHub
2. Use the repository URL in the Codebase Q&A interface

## Expected Behavior

The application should:

✅ Process all 5 files successfully
✅ Create approximately 10-15 code chunks (depending on chunk size)
✅ Answer questions about authentication, database, HTTP, and error handling
✅ Provide exact file paths and line numbers
✅ Show relevant code snippets from the files

## Notes

- This is a simplified example codebase
- Code is for demonstration purposes
- Some implementations are simplified
- Focus is on testable patterns and structures

## File Statistics

- Total files: 5
- Python files: 4
- JavaScript files: 1
- Total lines: ~600-700
- Expected chunks: 10-15
