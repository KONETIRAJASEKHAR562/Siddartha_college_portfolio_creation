#!/usr/bin/env python3
"""Generate a real 2-page resume PDF for Rajasekhar Koneti from portfolio data."""
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

OUT = "/sessions/nifty-upbeat-maxwell6ee50c/mnt/outputs/Rajasekhar_Koneti_Resume.pdf"

NAVY = colors.HexColor("#1F3864")
DARK = colors.HexColor("#222222")
GREY = colors.HexColor("#555555")
ACCENT = colors.HexColor("#B7791F")  # warm gold, echoes portfolio amber
LINE = colors.HexColor("#B7791F")

name_style = ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=24, leading=28, textColor=NAVY)
title_style = ParagraphStyle("title", fontName="Helvetica", fontSize=12, leading=15, textColor=ACCENT)
body_style = ParagraphStyle("body", fontName="Helvetica", fontSize=10.5, leading=14.5, textColor=DARK)
body_small = ParagraphStyle("body_small", parent=body_style, fontSize=10, leading=13.5)
bullet_style = ParagraphStyle("bullet", parent=body_style, leftIndent=14, bulletIndent=4, spaceAfter=2)
sec_style = ParagraphStyle("section", fontName="Helvetica-Bold", fontSize=13, leading=16, textColor=NAVY, spaceBefore=14, spaceAfter=6)
subhead_style = ParagraphStyle("subhead", fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=DARK, spaceBefore=8, spaceAfter=2)
meta_style = ParagraphStyle("meta", fontName="Helvetica-Oblique", fontSize=10, leading=13, textColor=GREY)

def hr():
    t = Table([[""]], colWidths=[7.0*inch])
    t.setStyle(TableStyle([("LINEBELOW", (0,0), (-1,-1), 1.2, LINE), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 4)]))
    return t

def section(title):
    return [Paragraph(title.upper(), sec_style), hr(), Spacer(1, 4)]

def bullet(text):
    return Paragraph(text, bullet_style, bulletText="•")

story = []

# Header
story.append(Paragraph("Rajasekhar Koneti", name_style))
story.append(Spacer(1, 2))
story.append(Paragraph("Software Engineer &nbsp;|&nbsp; Java Developer &nbsp;|&nbsp; Full-Stack Developer", title_style))
story.append(Spacer(1, 6))
story.append(Paragraph("Perur, Kurnool, Andhra Pradesh, India — 518510", meta_style))
story.append(Paragraph("konetirajasekhar1408@gmail.com &nbsp;|&nbsp; +91 76718 71140", meta_style))
story.append(Paragraph("GitHub: github.com/KONETIRAJASEKHAR562 &nbsp;|&nbsp; LinkedIn: linkedin.com/in/rajasekhar-koneti-5b9417226", meta_style))

# Summary
story += section("Professional Summary")
story.append(Paragraph(
    "Recent B.Tech Computer Science Engineering graduate from Siddhartha College, Tirupati, with hands-on "
    "experience building full-stack applications in Java (Spring Boot, Hibernate, JWT) and Python (NLP, "
    "machine learning), plus responsive frontend projects in HTML, CSS, JavaScript, and React. Actively "
    "upskilling in testing tools and DevOps deployment, and seeking fresher software engineering "
    "opportunities where I can contribute, grow, and keep building.", body_style))

# Education
story += section("Education")
story.append(Paragraph("B.Tech, Computer Science Engineering — Siddhartha College, Tirupati", subhead_style))
story.append(Paragraph("Recent Graduate", meta_style))
story.append(bullet("Core subjects: Data Structures, DBMS, Operating Systems, Java, Python"))
story += section("Career Goal")
story.append(bullet("Start as a Software Engineer / Full-Stack Developer"))
story.append(bullet("Deepen skills in Spring Boot, React, and cloud deployment"))
story.append(bullet("Upskilling in testing tools and DevOps"))

# Skills
story += section("Technical Skills")
skills = [
    ("Programming", "C, Java, Python, JavaScript, Data Structures"),
    ("Web Development", "HTML, CSS, React.js, Node.js"),
    ("Databases", "DBMS, MySQL, Oracle DB, SQL Server"),
    ("Backend & Tools", "Spring Boot, Hibernate, JWT, Git & GitHub, Figma"),
]
rows = [[Paragraph(f"<b>{k}:</b>", body_small), Paragraph(v, body_small)] for k, v in skills]
t = Table(rows, colWidths=[1.9*inch, 5.1*inch])
t.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP"), ("TOPPADDING", (0,0), (-1,-1), 2), ("BOTTOMPADDING", (0,0), (-1,-1), 2)]))
story.append(t)

# Projects
story += section("Projects")
projects = [
    ("Bank Management System", "Java • Spring Boot • JPA • Hibernate • JWT",
     "Backend banking application built with Spring Boot, Spring Data JPA, and Hibernate, secured with JWT authentication."),
    ("Student Record System", "Java • MySQL • Web App",
     "Admin-based student management system to create student accounts, store marks, and calculate percentage and grade — with account deletion, online assessment submission, and professor evaluation."),
    ("Resume Screening Using NLP", "Python • NLP • Machine Learning",
     "NLP-based resume screening project that helps match resumes to job requirements efficiently."),
    ("YouTube Transcript Summarizer", "Python • BART • TF-IDF • NLP",
     "Summarize YouTube video transcripts automatically using the BART transformer model combined with TF-IDF."),
    ("Chat Application", "Java • Full Stack • Real-time",
     "Real-time chatting application with core messaging features, built using Java full-stack technologies."),
    ("To-Do List Application", "HTML • CSS • JavaScript — Live: konetirajasekhar562.github.io/TO-DO-List-application",
     "Add, edit, delete, and complete tasks with filtering by completed or pending status."),
    ("Calculator App", "HTML • CSS • JavaScript — Live: konetirajasekhar562.github.io/Calculator",
     "Calculator performing addition, subtraction, multiplication, and division — with a dark/light theme switcher."),
]
for title, tech, desc in projects:
    story.append(Paragraph(title, subhead_style))
    story.append(Paragraph(tech, meta_style))
    story.append(Paragraph(desc, body_small))
    story.append(Spacer(1, 3))

# Experience highlights
story += section("Experience Highlights")
for b in [
    "<b>Web Development</b> (HTML, CSS, JavaScript): Built responsive websites and frontend projects including Calculator, To-Do List, and full-stack integrations.",
    "<b>Backend Systems</b> (Java, Spring Boot, MySQL): Developed Bank Management System and Student Record System with JWT authentication and database integration.",
    "<b>AI &amp; NLP</b> (Python, BART, TF-IDF): Built Resume Screening and YouTube Transcript Summarizer using machine learning and NLP techniques.",
    "<b>Real-time Chat</b> (Java Full-Stack): Created a real-time chatting application with messaging features.",
    "<b>DevOps Upskilling</b>: Currently upskilling in testing tools and DevOps deployment for production-ready applications.",
]:
    story.append(bullet(b))

doc = SimpleDocTemplate(OUT, pagesize=letter,
                        leftMargin=0.65*inch, rightMargin=0.65*inch,
                        topMargin=0.6*inch, bottomMargin=0.6*inch,
                        title="Rajasekhar Koneti — Resume",
                        author="Rajasekhar Koneti")
doc.build(story)
print("Wrote", OUT)
