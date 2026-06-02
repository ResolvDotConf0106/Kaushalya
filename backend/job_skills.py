SKILLS = [
    "linux","rhel","sles","ubuntu","centos","rocky",
    "bash","python","ansible","terraform",
    "docker","kubernetes","aws","azure",
    "git","kvm","libvirt","dns","ssh","ftp","rest api"
]

def extract_job_skills(text):
    if not text:
        return []

    text = text.lower()

    found = []

    for skill in SKILLS:
        if skill in text:
            found.append(skill)

    return list(set(found))
