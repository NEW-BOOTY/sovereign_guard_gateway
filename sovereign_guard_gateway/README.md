# Sovereign Guard Gateway

A FastAPI-based gateway service for routing, filtering, and processing AI requests.  
Designed for deployment on Railway, Render, or any container-based platform.

## 🚀 Deployment (Railway)

1. Push this project to GitHub.
2. Create a new Railway project.
3. Select "Deploy from GitHub Repo".
4. Add your environment variables in Railway → Variables.
5. Railway will automatically install dependencies and start the server.

## 📁 Project Structure

sovereign_guard_gateway/
│
├── app/                # Routers, logic, modules
├── main.py             # FastAPI entrypoint
├── requirements.txt    # Python dependencies
├── Procfile            # Railway start command
├── .gitignore          # Repo ignore rules
└── README.md           # Project documentation

## 🛠 Running Locally

 pip install -r requirements.txt
uvicorn main:app --reload
Code

## 🔐 Environment Variables

Create a `.env` file (not committed to GitHub):

PORT=8000
ENVIRONMENT=development
INTERNAL_ADMIN_KEY=change_this
Code

## 📄 License

Proprietary. All rights reserved.