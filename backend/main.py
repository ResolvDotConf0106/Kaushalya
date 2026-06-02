from fastapi import FastAPI, UploadFile, File
from pypdf import PdfReader
import os

from backend.skills import extract_skills
from backend.jobs import fetch_jobs
from backend.job_skills import extract_job_skills
from backend.matcher import match_score

app = FastAPI()

UPLOAD_DIR = "resumes"
os.makedirs(UPLOAD_DIR, exist_ok=True)

USER_SKILLS = []


@app.get("/")
def home():
    return {"status": "running"}


@app.post("/upload")
async def upload_resume(file: UploadFile = File(...)):

    global USER_SKILLS

    filepath = os.path.join(UPLOAD_DIR, file.filename)

    with open(filepath, "wb") as f:
        f.write(await file.read())

    reader = PdfReader(filepath)

    text = ""

    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text()

    USER_SKILLS = extract_skills(text)

    return {
        "skills": USER_SKILLS,
        "count": len(USER_SKILLS)
    }


@app.get("/jobs/match")
def match_jobs():

    global USER_SKILLS

    if not USER_SKILLS:
        return {"error": "Upload resume first"}

    jobs = fetch_jobs()

    results = []

    for job in jobs:

        desc = (
            job.get("job_description", "") +
            job.get("education_and_skills", "")
        )

        job_skills = extract_job_skills(desc)

        score = match_score(USER_SKILLS, job_skills)

        results.append({
            "title": job.get("title"),
            "company": job.get("company"),
            "location": job.get("location"),
            "score": score,
            "apply": job.get("apply_link")
        })

    results = sorted(results, key=lambda x: x["score"], reverse=True)

    return {
        "user_skills": USER_SKILLS,
        "jobs": results[:20]
    }
