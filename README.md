# Cloud-Ready Expense Tracker

A modern, interactive expense tracker with a FastAPI backend and a React/TypeScript frontend.

## Local Development

### Backend (Python/FastAPI)
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run backend:
   ```bash
   uvicorn app.main:app --reload
   ```
3. Seed mock data:
   ```bash
   python seed.py
   ```
4. Run tests:
   ```bash
   pytest tests/test_backend.py
   ```

### Frontend (React/Vite)
1. Navigate to frontend directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Run dev server:
   ```bash
   npm run dev
   ```

## Local Testing with Docker

To test the production-ready containerized app:
```bash
docker-compose up --build
```
The app will be available at `http://localhost:8080`.

## Google Cloud Deployment

1. Build & Push to Artifact Registry:
   ```bash
   gcloud builds submit --tag gcr.io/[PROJECT_ID]/expense-tracker
   ```
2. Deploy to Cloud Run:
   ```bash
   gcloud run deploy expense-tracker --image gcr.io/[PROJECT_ID]/expense-tracker --platform managed
   ```

## Alternative: Vercel + Render Deployment (Fastest)

### 1. Backend on Render.com
1. Connect your GitHub repo to Render as a **Web Service**.
2. Render will automatically detect `render.yaml`.
3. Set the following environment variable in Render's dashboard:
   - `FRONTEND_URL`: Your Vercel URL (e.g., `https://my-app.vercel.app`)

### 2. Frontend on Vercel.com
1. Connect your GitHub repo to Vercel.
2. Set the **Root Directory** to `frontend`.
3. Set the following environment variable in Vercel's dashboard:
   - `VITE_API_URL`: Your Render backend URL (e.g., `https://expense-tracker-api.onrender.com`)
4. Vercel will build and deploy your UI!
