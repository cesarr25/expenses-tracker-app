# Stage 1: Build Frontend
FROM node:20-slim AS frontend-build
WORKDIR /frontend
COPY frontend/package*.json ./
RUN npm install
COPY frontend/ ./
RUN npm run build

# Stage 2: Serve Backend & Frontend
FROM python:3.11-slim
WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy backend code
COPY app/ ./app/

# Copy frontend build artifacts to a static directory
COPY --from=frontend-build /frontend/dist ./static

# Script to serve static files from FastAPI
# We'll modify app/main.py slightly to serve static files in production
RUN echo 'from fastapi.staticfiles import StaticFiles\n\
from .app.main import app\n\
import os\n\
\n\
if os.path.exists("static"):\n\
    app.mount("/", StaticFiles(directory="static", html=True), name="static")\n\
' > server.py

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]
