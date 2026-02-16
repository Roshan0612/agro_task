# Deployment Guide

This guide provides step-by-step instructions for deploying the Codebase Q&A application to various platforms.

## Prerequisites

- GitHub repository with your code
- OpenAI API key
- Account on deployment platform (Render, Railway, or Vercel)

## Option 1: Deploy to Render

Render is recommended for its simplicity and free tier.

### Backend Deployment on Render

1. **Create Web Service**
   - Go to [render.com](https://render.com) and sign in
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Select the repository

2. **Configure Service**
   - **Name:** `codebase-qa-backend`
   - **Root Directory:** `backend`
   - **Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`

3. **Add Environment Variables**
   Click "Environment" tab and add:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   OPENAI_MODEL=gpt-4o-mini
   EMBEDDING_MODEL=text-embedding-3-small
   DATABASE_URL=sqlite+aiosqlite:///./codebase_qa.db
   MAX_REPO_SIZE_MB=5
   CHUNK_SIZE_LINES=500
   TOP_K_RESULTS=5
   CORS_ORIGINS=https://your-frontend-url.onrender.com
   ```

4. **Deploy**
   - Click "Create Web Service"
   - Wait for deployment to complete
   - Note the URL (e.g., `https://codebase-qa-backend.onrender.com`)

### Frontend Deployment on Render

1. **Create Static Site**
   - Click "New +" → "Static Site"
   - Connect your GitHub repository
   - Select the repository

2. **Configure Site**
   - **Name:** `codebase-qa-frontend`
   - **Root Directory:** `frontend`
   - **Build Command:** `npm install && npm run build`
   - **Publish Directory:** `dist`

3. **Add Environment Variables**
   ```
   VITE_API_URL=https://codebase-qa-backend.onrender.com
   ```

4. **Update Backend CORS**
   - Go back to backend service
   - Update `CORS_ORIGINS` to include frontend URL

5. **Deploy**
   - Click "Create Static Site"
   - Access your app at the provided URL

## Option 2: Deploy to Railway

Railway provides a seamless full-stack deployment.

### Full-Stack Deployment

1. **Create New Project**
   - Go to [railway.app](https://railway.app) and sign in
   - Click "New Project" → "Deploy from GitHub repo"
   - Select your repository

2. **Deploy Backend**
   - Click "Add Service" → "GitHub Repo"
   - **Settings:**
     - Root Directory: `backend`
     - Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
   
3. **Add Environment Variables to Backend**
   - Click on backend service → "Variables"
   - Add all variables from `.env.example`
   - Set `CORS_ORIGINS` to include frontend URL

4. **Deploy Frontend**
   - Click "Add Service" → "GitHub Repo" (same repo)
   - **Settings:**
     - Root Directory: `frontend`
     - Build Command: `npm install && npm run build`
     - Start Command: `npm run preview -- --host 0.0.0.0 --port $PORT`
   
5. **Configure Frontend Environment**
   - Add variable: `VITE_API_URL=<backend-url>`

6. **Generate Domain**
   - Click on each service → "Settings" → "Generate Domain"
   - Note both URLs

7. **Update CORS**
   - Update backend `CORS_ORIGINS` with frontend URL

## Option 3: Deploy to Vercel + Render

Frontend on Vercel, Backend on Render.

### Backend on Render
Follow "Backend Deployment on Render" steps above.

### Frontend on Vercel

1. **Install Vercel CLI** (or use dashboard)
   ```bash
   npm install -g vercel
   ```

2. **Navigate to Frontend**
   ```bash
   cd frontend
   ```

3. **Deploy**
   ```bash
   vercel
   ```

4. **Configure Environment**
   - When prompted, add environment variable:
     ```
     VITE_API_URL=https://your-backend-url.onrender.com
     ```

5. **Production Deployment**
   ```bash
   vercel --prod
   ```

Alternatively, use Vercel Dashboard:
- Import GitHub repository
- Set root directory to `frontend`
- Add environment variable `VITE_API_URL`
- Deploy

## Docker Deployment

### Build and Run with Docker

1. **Build Backend Image**
   ```bash
   cd backend
   docker build -t codebase-qa-backend .
   ```

2. **Run Backend Container**
   ```bash
   docker run -d \
     --name codebase-qa-backend \
     -p 8000:8000 \
     -e OPENAI_API_KEY=your_key_here \
     -e OPENAI_MODEL=gpt-4o-mini \
     -e EMBEDDING_MODEL=text-embedding-3-small \
     codebase-qa-backend
   ```

3. **Build Frontend** (local)
   ```bash
   cd frontend
   npm install
   npm run build
   ```

4. **Serve Frontend** (with nginx or serve)
   ```bash
   npm install -g serve
   serve -s dist -p 5173
   ```

### Docker Compose (Optional)

Create `docker-compose.yml` in project root:

```yaml
version: '3.8'

services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - OPENAI_MODEL=gpt-4o-mini
      - EMBEDDING_MODEL=text-embedding-3-small
    volumes:
      - ./data:/app/data

  frontend:
    build: ./frontend
    ports:
      - "5173:5173"
    environment:
      - VITE_API_URL=http://localhost:8000
    depends_on:
      - backend
```

Run with:
```bash
docker-compose up -d
```

## Post-Deployment Checklist

### Backend
- [ ] Backend URL is accessible
- [ ] `/api/status` endpoint returns OK
- [ ] OpenAI API key is working
- [ ] Database is initialized
- [ ] Logs show no errors

### Frontend
- [ ] Frontend loads without errors
- [ ] Can connect to backend API
- [ ] File upload works
- [ ] Query submission works
- [ ] Status page shows all OK

### Security
- [ ] API keys are in environment variables (not code)
- [ ] CORS is configured correctly
- [ ] HTTPS is enabled (automatic on Render/Vercel)
- [ ] `.env` file is not committed

## Troubleshooting

### Backend Issues

**Issue:** "OpenAI API error"
- **Solution:** Check API key is correct and has credits

**Issue:** "Database connection failed"
- **Solution:** Ensure DATABASE_URL is correct, check file permissions

**Issue:** "Module not found"
- **Solution:** Verify all dependencies in `requirements.txt` installed

**Issue:** "Port already in use"
- **Solution:** Change PORT environment variable or stop conflicting service

### Frontend Issues

**Issue:** "Failed to fetch from API"
- **Solution:** Check VITE_API_URL is correct, verify CORS settings

**Issue:** "Build failed"
- **Solution:** Run `npm install` locally, check for syntax errors

**Issue:** "Environment variables not working"
- **Solution:** Ensure variables start with `VITE_`, rebuild after changes

### Deployment Platform Issues

**Issue:** "Deployment keeps failing"
- **Solution:** Check build logs, ensure all dependencies and configs are correct

**Issue:** "App crashes after deployment"
- **Solution:** Check application logs, verify environment variables

**Issue:** "Slow cold starts" (Render free tier)
- **Solution:** Expected behavior on free tier, upgrade to paid plan

## Monitoring

### Logs
- **Render:** Service → "Logs" tab
- **Railway:** Service → "Observability"
- **Vercel:** Project → "Logs"

### Metrics to Monitor
- API response times
- Error rates
- OpenAI token usage
- Database size
- Request volume

### Recommended Tools
- Sentry for error tracking
- LogRocket for session replay
- OpenAI dashboard for usage
- Uptime monitoring (e.g., UptimeRobot)

## Scaling Considerations

### Database
- Migrate from SQLite to PostgreSQL for production
- Use connection pooling
- Add database backups

### Vector Store
- Consider managed vector database (Pinecone, Weaviate)
- Implement caching layer
- Optimize index size

### API
- Add rate limiting
- Implement caching (Redis)
- Use CDN for static assets
- Consider serverless for variable loads

### Cost Optimization
- Monitor OpenAI usage
- Implement request caching
- Set up alerts for high usage
- Consider batch processing

## Backup and Recovery

### Database Backup
```bash
# Backup SQLite database
cp codebase_qa.db backups/codebase_qa_$(date +%Y%m%d).db
```

### Vector Store Backup
```bash
# Backup FAISS indexes
tar -czf backups/faiss_$(date +%Y%m%d).tar.gz data/faiss_index/
```

### Automated Backups
Set up cron job or scheduled task:
```bash
0 2 * * * /path/to/backup-script.sh
```

## Support

For deployment issues:
1. Check application logs
2. Review environment variables
3. Verify API connections
4. Check platform status pages
5. Consult platform documentation

## Additional Resources

- [Render Documentation](https://render.com/docs)
- [Railway Documentation](https://docs.railway.app)
- [Vercel Documentation](https://vercel.com/docs)
- [FastAPI Deployment](https://fastapi.tiangolo.com/deployment/)
- [Vite Deployment](https://vitejs.dev/guide/static-deploy.html)
