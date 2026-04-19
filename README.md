# CarFlix — AI Car Recommendation System

A Netflix-style AI Car Recommendation System built with React, Vite, Tailwind CSS, FastAPI, and Python.

## Features
- **Netflix Theme**: Dark mode, horizontally scrolling rows, red accents, hero banner.
- **AI Recommendation Engine**: Rule-based scoring system analyzing budget, body type, fuel choices, and use case.
- **Synthetic Dataset**: 400 unique cars automatically generated containing all required feature combinations.
- **Explainable AI**: Showing "Why this?" explanations along with match scores for recommended vehicles.
- **Dynamic Filtering**: Apply side-panel filters instantly to view custom rows structure.

## Resume Bullet Example
> Built a Netflix-style AI car recommendation web app using React and Python that personalized vehicle suggestions based on budget, fuel type, body style, and usage preferences, with explainable match scoring and interactive recommendation rows.

## Tech Stack
**Frontend**: React (Vite), Tailwind CSS, Framer Motion, Lucide React, Axios.
**Backend**: FastAPI, Pandas, Uvicorn, Python 3.10+.

## Getting Started

### 1. Setup Backend
Navigate into the backend and start the server:
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Generate the dataset (run once)
python generate_dataset.py

# Start the API server
uvicorn main:app --reload --port 8000
```
*Backend will run at http://localhost:8000.*

### 2. Setup Frontend
Navigate into the frontend and start the Dev Server:
```bash
cd frontend
npm install
npm run dev
```
*Frontend will run at http://localhost:5173.*

## Deployment Strategy
**Frontend (Vercel)**
- Set the Build Command to `npm run build` and Output Directory to `dist`.
- Update the API base URL inside `App.jsx` from `localhost:8000` to the deployed backend URL.

**Backend (Render)**
- Create a Web Service connected to your repository.
- Build Command: `pip install -r requirements.txt && python generate_dataset.py`
- Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
