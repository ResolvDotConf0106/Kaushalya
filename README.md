🧠 Kaushalya

“Where skills meet opportunity… and unemployment fears lag behind.”

Kaushalya is an AI-powered job-matching system that reads your resume, extracts your skills, and throws you into the job market like:

“don’t worry bro, I got this 💀”

Built as a personal project with heavy assistance from ChatGPT (aka my side-chef 🤝).

⚡ What it does (no cap)
📄 Reads your resume (PDF) like a recruiter on steroids
🧠 Extracts your skills automatically
🌐 Pulls real jobs from IndianAPI
🔥 Matches you with jobs using skill-based scoring
🏆 Ranks jobs so you don’t suffer scrolling LinkedIn at 2AM
💀 Why this exists

Because:

LinkedIn = 90% reposts
Job hunting = emotional damage
ATS systems = gatekeeping NPCs

So I built my own matchmaking system. Simple.

🛠️ Tech Stack
⚡ FastAPI (because Flask felt too chill)
🐍 Python (obviously)
📑 PyPDF (resume extraction wizardry)
🌍 Requests (job API goblin)
🚀 How it works
Upload Resume 📄
   ↓
Skill Extraction 🧠
   ↓
Fetch Jobs 🌐
   ↓
Match Like Tinder 💘
   ↓
Ranked Job List 🏆
📡 API Endpoints
📄 Upload Resume

POST /upload

Upload your PDF and get your skill personality unlocked.

🔍 Get Job Matches

GET /jobs/match

Returns jobs ranked by how “hireable” you are.

🧪 Example Output
{
  "skill": ["linux", "aws", "bash"],
  "jobs": [
    {
      "title": "Linux Engineer",
      "score": 95,
      "vibe": "you got this 💪"
    }
  ]
}
🚧 Status

🟡 In progress (but already kinda dangerous)

🔮 Coming soon (if I don’t get lazy)
🤖 AI roast system for your resume
📊 Skill gap analysis (“bro learn Kubernetes 💀”)
⚡ Auto-apply bot (final boss mode)
📱 Fancy dashboard so it looks like SaaS
💡 Vision

Turn job hunting from:

“I hate my life scrolling LinkedIn”

to:

“Jobs come to me now 😌”

👨‍💻 Credits

Built by: ResolvDotConf0106
Co-pilot: 🤝 ChatGPT (paid internship, no salary yet)
Mood: 💀 caffeine + ambition + bad decisions
