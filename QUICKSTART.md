# Quick Start Guide

Get the Codebase Q&A application running in 5 minutes!

## Prerequisites

- Python 3.9+ installed
- Node.js 16+ installed
- OpenAI API key ([get one here](https://platform.openai.com/api-keys))

## Step 1: Clone or Download

If you have this project, navigate to it:
```bash
cd Aggroso
```

## Step 2: Set Up Environment Variables

1. Copy the example environment file:
   ```bash
   copy .env.example .env
   ```
   (On Mac/Linux: `cp .env.example .env`)

2. Edit `.env` and add your OpenAI API key:
   ```
   OPENAI_API_KEY=sk-your-actual-key-here
   ```

## Step 3: Start the Backend

1. Open a terminal and navigate to backend:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Start the server:
   ```bash
   python main.py
   ```

   You should see:
   ```
   INFO:     Uvicorn running on http://0.0.0.0:8000
   ```

   ✅ Backend is running on http://localhost:8000

## Step 4: Start the Frontend

1. Open a NEW terminal and navigate to frontend:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm run dev
   ```

   You should see:
   ```
   VITE ready in XXX ms
   ➜  Local:   http://localhost:5173/
   ```

   ✅ Frontend is running on http://localhost:5173

## Step 5: Use the Application

1. Open your browser and go to: **http://localhost:5173**

2. **Upload a codebase:**
   - **Option A:** Upload the test repository
     - Create a ZIP of the `test-repo` folder
     - Click "Choose ZIP File" and upload it
   - **Option B:** Use a GitHub repository
     - Enter: `https://github.com/yourusername/yourrepo`
     - Click "Clone & Process"

3. **Wait for processing** (10-30 seconds depending on size)

4. **Ask a question:**
   - Try: "Where is authentication handled?"
   - Or: "How are retries implemented?"
   - Click "Ask"

5. **View the answer** with source code references!

## Quick Test with Sample Repo

Use the included test repository:

1. In the `test-repo` folder, create a ZIP:
   ```bash
   # Windows PowerShell
   Compress-Archive -Path test-repo\* -DestinationPath test-repo.zip
   
   # Mac/Linux
   zip -r test-repo.zip test-repo/
   ```

2. Upload `test-repo.zip` through the web interface

3. Ask these questions:
   - "Where is authentication handled?"
   - "How are database connection retries implemented?"
   - "How is error handling done?"

## Troubleshooting

### "OpenAI API error"
- Check your API key in `.env` is correct
- Verify you have credits: https://platform.openai.com/usage

### "Backend won't start"
- Ensure Python 3.9+ is installed: `python --version`
- Check port 8000 is free
- Look for error messages in the terminal

### "Frontend won't start"
- Ensure Node.js is installed: `node --version`
- Try deleting `node_modules` and running `npm install` again
- Check port 5173 is free

### "Cannot connect to backend"
- Verify backend is running on port 8000
- Check the terminal for errors
- Try accessing http://localhost:8000/docs

### "Upload fails"
- Ensure file is a ZIP
- Check file size < 5MB
- Make sure ZIP contains code files (.py, .js, .ts, etc.)

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check [DEPLOYMENT.md](DEPLOYMENT.md) for production deployment
- Review [AI_NOTES.md](AI_NOTES.md) to understand how AI is used

## System Status

Check if everything is working:
- Visit: http://localhost:5173
- Click "System Status" button
- All three indicators should show "OK"

## Need Help?

- Check the logs in both terminal windows
- Visit http://localhost:8000/docs for API documentation
- Review error messages carefully
- Ensure all prerequisites are installed

---

**Congratulations! You're ready to explore code with AI! 🎉**
