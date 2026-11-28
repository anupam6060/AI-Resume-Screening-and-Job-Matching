
from reportlab.pdfgen import canvas
from pathlib import Path

from modules.batch_processor import process_multiple_resumes


# Create sample resume PDFs
folder = Path("sample_resumes")
folder.mkdir(exist_ok=True)

sample_resumes = {
    "Rahul.pdf": [
        "RAHUL SHARMA",
        "B.Tech in Computer Science",
        "Skills: Python, SQL, HTML, CSS",
        "Experience: Fresher"
    ],
    "Aman.pdf": [
        "AMAN KUMAR",
        "Bachelor degree in Computer Science",
        "Skills: Python, SQL, Django, HTML, CSS, JavaScript",
        "Experience: 1 year experience"
    ],
    "Priya.pdf": [
        "PRIYA SINGH",
        "B.Tech in Computer Science",
        "Skills: Python, Java, Machine Learning",
        "Experience: Fresher"
    ]
}


for filename, lines in sample_resumes.items():
    pdf = canvas.Canvas(str(folder / filename))

    y = 750
    for line in lines:
        pdf.drawString(80, y, line)
        y -= 30

    pdf.save()


# Simulate uploaded PDF files
class TestUploadedFile:
    def __init__(self, path):
        self.name = path.name
        self.path = path

    def read(self):
        return self.path.read_bytes()


uploaded_files = [
    TestUploadedFile(path)
    for path in folder.glob("*.pdf")
]


job_description = """
Python Developer Required.
Skills: Python, SQL, Django, HTML, CSS, JavaScript.
Bachelor degree in Computer Science required.
0-2 years experience.
"""


# Process all resumes
results = process_multiple_resumes(
    uploaded_files,
    job_description
)


# Display ranking
print("\n===== CANDIDATE RANKING =====\n")

for rank, candidate in enumerate(results, start=1):
    print("Rank:", rank)
    print("Resume:", candidate["filename"])
    print("Status:", candidate["status"])
    print("Overall Score:", candidate["overall_score"])

    if candidate["status"] == "Processed":
        print("Matched Skills:", candidate["skills"]["matched_skills"])
        print("Missing Skills:", candidate["skills"]["missing_skills"])

    print("-----------------------------")
