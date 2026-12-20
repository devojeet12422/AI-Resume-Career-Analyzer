# 🤖 AI Resume & Career Analyzer

**Upload your resume. Discover suitable career paths. Find the skills you need to become job-ready.**

A Streamlit web app that analyses a PDF resume, scores its ATS compatibility and quality, detects the skills it contains, matches them against 9 career profiles, and builds a personalised learning roadmap for the gaps.

▶️ **Live demo (no sign-in):** [devojeet12422.github.io/resume-analyzer.html](https://devojeet12422.github.io/resume-analyzer.html) — paste resume text, get ATS score, career matches and roadmap. Your resume never leaves your browser.

🖥️ **Full Streamlit app (PDF upload):** [ai-resume-career-analyzer.streamlit.app](https://ai-resume-career-analyzer-ntqusxyc44mjqcz7kmjycm.streamlit.app/)

Built by [Devojeet Dey](https://github.com/devojeet12422) · [Portfolio](https://devojeet12422.github.io/)

---

## ✨ Features

- 📄 **PDF resume upload** with text extraction via PyMuPDF
- 🎯 **ATS compatibility score** — checks contact details, section structure (education, experience, projects, skills, certifications), resume length and keyword coverage, with a clear strong / needs-improvement verdict
- 🔎 **Detailed ATS & resume checks** with per-check scores and concrete improvement suggestions
- 🧩 **Skill detection** — finds which skills from each career profile already appear in your resume
- 🏆 **Career profile matching** across 9 profiles: Web, Frontend, Backend and Full Stack Developer, Software Developer, Data Analyst, Data Scientist, Machine Learning Engineer and AI Engineer
- 📚 **Personalised learning roadmap** listing the missing skills for your strongest matches

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| UI | Streamlit |
| PDF parsing | PyMuPDF |
| Analysis | Python (`re`-based skill matching, rule-based ATS scoring) |

## 🏗️ How It Works

```
Upload PDF resume
        │
        ▼
Extract text with PyMuPDF
        │
        ▼
ATS & quality analysis ──► score, checks, suggestions
        │
        ▼
Detect skills ──► Match against 9 career profiles
        │
        ▼
Career readiness + personalised learning roadmap
```

## 🚀 Run It Locally

```bash
git clone https://github.com/devojeet12422/AI-Resume-Career-Analyzer.git
cd AI-Resume-Career-Analyzer
pip install -r requirements.txt
streamlit run app.py
```

No API key needed — the analysis runs entirely in the app.

## 📂 Project Structure

```
AI-Resume-Career-Analyzer/
├── app.py             # Streamlit UI, ATS scoring, skill & career matching
├── requirements.txt
└── README.md
```

## 🔭 Roadmap

- [ ] Support DOCX resumes as well as PDF
- [ ] Job-description matching: paste a JD and see your match percentage
- [ ] LLM-powered, role-specific resume rewriting suggestions
- [ ] Downloadable analysis report (PDF)
- [ ] Unit tests for the ATS scoring and skill-matching logic

## 📄 Licence

MIT — see [LICENSE](LICENSE).
