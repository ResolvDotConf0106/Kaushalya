SKILLS = [
    "linux",
    "rhel",
    "sles",
    "ubuntu",
    "centos",
    "rocky",
    "bash",
    "python",
    "ansible",
    "terraform",
    "docker",
    "kubernetes",
    "aws",
    "azure",
    "git",
    "kvm",
    "libvirt",
    "pacemaker",
    "corosync",
    "zabbix",
    "nfs",
    "dns",
    "ftp",
    "ssh",
    "rest api"
]


def extract_skills(text):
    text = text.lower()
    found = []

    for skill in SKILLS:
        if skill in text:
            found.append(skill)

    return sorted(list(set(found)))
