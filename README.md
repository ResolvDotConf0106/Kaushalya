🧠 Kaushalya

“Where skills meet opportunity.”

Kaushalya is an intelligent job-matching system that understands your skills from your resume and connects you with the most relevant job opportunities in real time.

Built as a personal AI project by me, with some serious cooking help from my side chef 🤝 — ChatGPT — this is an in-progress system focused on smarter, automated job discovery.

⚡ What Kaushalya AI Does
📄 Extracts skills from your resume (PDF parsing)
🌐 Fetches real-time job listings via IndianAPI
🧠 Matches jobs using AI-style skill similarity scoring
🏆 Ranks and recommends the best opportunities for you
🛠️ Tech Stack
⚡ FastAPI — backend framework
🐍 Python — core logic
📑 PyPDF — resume parsing
🌍 Requests — API integration layer
✨ Key Features
Smart resume → skill extraction engine
Live job data integration
AI-style job ranking system
Personalized job recommendations
Lightweight REST API architecture
🚀 Getting Started
1. Install dependencies
pip install -r requirements.txt
2. Run the backend server
uvicorn backend.main:app --host 0.0.0.0 --port 8000
📡 API Endpoints
📄 Upload Resume
POST /upload

Upload your resume PDF and extract skills automatically.

🔍 Get Job Matches
GET /jobs/match

Returns ranked job recommendations based on extracted skills.

🧠 How It Works
Upload resume 📄
System extracts technical + soft skills 🧠
Fetches live job listings 🌐
Compares skills with job requirements ⚡
Ranks best matches 🏆
🚧 Project Status

🟡 In active development (personal project)

Planned upgrades:

🤖 AI resume improvement suggestions
📊 Skill gap analysis engine
🔁 Auto job application system
🧠 LLM-powered matching improvements
📱 Frontend dashboard
💡 Vision

To build an AI career companion that doesn’t just find jobs —
but helps you become job-ready automatically.

👨‍💻 Credits
Built by: ResolvDotConf0106
AI Assistance: ChatGPT 🤝
Idea: Personal AI job automation system
