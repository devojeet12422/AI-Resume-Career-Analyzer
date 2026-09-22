import streamlit as st
import streamlit.components.v1 as components
import pymupdf
import re

# ==============================
# WELCOME SCREEN
# ==============================

if "welcome_shown" not in st.session_state:
    st.session_state.welcome_shown = False

if not st.session_state.welcome_shown:

    components.html("""
    <!DOCTYPE html>
    <html>
    <head>

    <style>

    body {
        margin: 0;
        padding: 20px;
        background: transparent;
        font-family: Arial, sans-serif;
    }

    .welcome {
        max-width: 850px;
        margin: auto;
        padding: 45px 35px;

        border-radius: 25px;

        background:
            linear-gradient(
                135deg,
                #111827,
                #1e293b,
                #312e81
            );

        border: 1px solid rgba(255,255,255,0.15);

        box-shadow:
            0 20px 60px rgba(0,0,0,0.45);

        text-align: center;

        animation: appear 0.8s ease-out;
    }

    @keyframes appear {

        from {
            opacity: 0;
            transform: translateY(40px) scale(0.95);
        }

        to {
            opacity: 1;
            transform: translateY(0) scale(1);
        }

    }

    .robot {

        font-size: 70px;

        animation: float 2s ease-in-out infinite;

    }

    @keyframes float {

        0%, 100% {
            transform: translateY(0);
        }

        50% {
            transform: translateY(-12px);
        }

    }

    .title {

        font-size: 40px;
        font-weight: bold;

        background:
            linear-gradient(
                90deg,
                #60a5fa,
                #a78bfa,
                #f472b6
            );

        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;

        margin-top: 10px;

    }

    .subtitle {

        color: #cbd5e1;

        font-size: 18px;

        line-height: 1.6;

        margin-top: 15px;

    }

    .cards {

        display: flex;

        justify-content: center;

        gap: 18px;

        margin-top: 35px;

    }

    .card {

        flex: 1;

        padding: 22px 15px;

        border-radius: 16px;

        background:
            rgba(255,255,255,0.07);

        border:
            1px solid rgba(255,255,255,0.12);

        transition: 0.3s;

    }

    .card:hover {

        transform: translateY(-8px);

        background:
            rgba(255,255,255,0.13);

    }

    .number {

        font-size: 32px;

    }

    .card-title {

        color: white;

        font-size: 17px;

        font-weight: bold;

        margin-top: 10px;

    }

    .card-text {

        color: #94a3b8;

        font-size: 13px;

        margin-top: 7px;

    }

    </style>

    </head>

    <body>

        <div class="welcome">

            <div class="robot">
                🤖
            </div>

            <div class="title">
                Welcome to AI Resume Career Analyzer
            </div>

            <div class="subtitle">

                Analyze your resume.<br>

                Discover suitable career paths.<br>

                Find the skills you need to become job-ready.

            </div>


            <div class="cards">

                <div class="card">

                    <div class="number">
                        1️⃣
                    </div>

                    <div class="card-title">
                        Upload Resume
                    </div>

                    <div class="card-text">
                        Upload your PDF resume
                    </div>

                </div>


                <div class="card">

                    <div class="number">
                        2️⃣
                    </div>

                    <div class="card-title">
                        AI Analysis
                    </div>

                    <div class="card-text">
                        Get ATS and career analysis
                    </div>

                </div>


                <div class="card">

                    <div class="number">
                        3️⃣
                    </div>

                    <div class="card-title">
                        Improve
                    </div>

                    <div class="card-text">
                        Find missing skills
                    </div>

                </div>

            </div>

        </div>

    </body>
    </html>
    """, height=550)


    st.write("")


    # Get Started button

    col1, col2, col3 = st.columns([1, 1, 1])

    with col2:

        if st.button(
            "🚀 Get Started",
            use_container_width=True
        ):

            st.session_state.welcome_shown = True

            st.rerun()


    st.stop()


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="AI Resume Career Analyzer",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Resume Career Analyzer")

st.write(
    "Upload your resume to discover suitable career profiles, "
    "analyze ATS compatibility, check resume quality, identify "
    "missing skills and create a learning roadmap."
)


# =========================================================
# CAREER PROFILES
# =========================================================

career_profiles = {

    "Web Developer": [
        "html",
        "css",
        "javascript",
        "git",
        "github",
        "rest api"
    ],

    "Frontend Developer": [
        "html",
        "css",
        "javascript",
        "react",
        "git",
        "github"
    ],

    "Backend Developer": [
        "python",
        "node.js",
        "express.js",
        "sql",
        "mongodb",
        "rest api",
        "git"
    ],

    "Full Stack Developer": [
        "html",
        "css",
        "javascript",
        "react",
        "node.js",
        "express.js",
        "mongodb",
        "sql",
        "git",
        "github",
        "rest api"
    ],

    "Software Developer": [
        "python",
        "java",
        "javascript",
        "sql",
        "git",
        "github"
    ],

    "Data Analyst": [
        "python",
        "sql",
        "pandas",
        "numpy",
        "excel",
        "power bi",
        "data analysis"
    ],

    "Data Scientist": [
        "python",
        "sql",
        "pandas",
        "numpy",
        "scikit-learn",
        "machine learning",
        "data analysis"
    ],

    "Machine Learning Engineer": [
        "python",
        "numpy",
        "pandas",
        "scikit-learn",
        "machine learning",
        "deep learning"
    ],

    "AI Engineer": [
        "python",
        "numpy",
        "pandas",
        "machine learning",
        "deep learning",
        "artificial intelligence"
    ]
}


# =========================================================
# LEARNING RECOMMENDATIONS
# =========================================================

learning_resources = {

    "html":
        "Learn HTML5, semantic elements, forms and accessibility.",

    "css":
        "Learn CSS, Flexbox, Grid, responsive design and animations.",

    "javascript":
        "Learn JavaScript, ES6+, DOM, events, async/await and APIs.",

    "react":
        "Learn React components, props, state, hooks and API integration.",

    "node.js":
        "Learn Node.js, npm, modules and backend development.",

    "express.js":
        "Learn Express routing, middleware and REST APIs.",

    "mongodb":
        "Learn MongoDB CRUD operations, queries and database design.",

    "sql":
        "Learn SQL, SELECT, JOIN, GROUP BY, subqueries and database design.",

    "git":
        "Learn Git commands, commits, branches and merging.",

    "github":
        "Learn GitHub repositories, branches and collaborative development.",

    "python":
        "Learn Python fundamentals, OOP, functions, files and libraries.",

    "java":
        "Learn Java OOP, collections, exceptions and JDBC.",

    "pandas":
        "Learn DataFrames, filtering, grouping, merging and data cleaning.",

    "numpy":
        "Learn arrays, indexing, vectorization and numerical operations.",

    "excel":
        "Learn formulas, lookup functions, PivotTables and charts.",

    "power bi":
        "Learn Power Query, data modeling, DAX and dashboards.",

    "data analysis":
        "Learn data cleaning, statistics, visualization and exploratory analysis.",

    "scikit-learn":
        "Learn preprocessing, classification, regression and model evaluation.",

    "machine learning":
        "Learn supervised learning, unsupervised learning and model evaluation.",

    "deep learning":
        "Learn neural networks, CNNs, training and deep learning frameworks.",

    "artificial intelligence":
        "Learn AI fundamentals, machine learning and intelligent systems.",

    "rest api":
        "Learn HTTP methods, JSON, APIs, authentication and API testing."
}


# =========================================================
# TEXT NORMALIZATION
# =========================================================

def normalize_text(text):

    text = text.lower()

    text = text.replace("-", " ")

    text = re.sub(r"\s+", " ", text)

    return text.strip()


# =========================================================
# CHECK WHETHER A SKILL EXISTS
# =========================================================

def contains_skill(text, skill):

    text = normalize_text(text)

    skill = normalize_text(skill)

    pattern = (
        r"(?<![a-z0-9+#])"
        + re.escape(skill)
        + r"(?![a-z0-9+#])"
    )

    return re.search(pattern, text) is not None


# =========================================================
# ATS + RESUME QUALITY ANALYSIS
# =========================================================

def analyze_resume_quality(resume_text, required_skills):

    text = normalize_text(resume_text)

    word_count = len(text.split())

    checks = []

    score = 0


    # -----------------------------------------------------
    # 1. CONTACT INFORMATION - 20 POINTS
    # -----------------------------------------------------

    email_found = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        resume_text
    ) is not None

    phone_found = re.search(
        r"(?:\+91[\s-]?)?[6-9]\d{9}",
        resume_text
    ) is not None

    linkedin_found = "linkedin" in text

    github_found = "github" in text


    contact_score = 0

    if email_found:
        contact_score += 5

    if phone_found:
        contact_score += 5

    if linkedin_found:
        contact_score += 5

    if github_found:
        contact_score += 5


    score += contact_score


    checks.append({
        "name": "Contact Information",
        "score": contact_score,
        "max": 20,
        "details": (
            f"Email: {'✓' if email_found else '✗'} | "
            f"Phone: {'✓' if phone_found else '✗'} | "
            f"LinkedIn: {'✓' if linkedin_found else '✗'} | "
            f"GitHub: {'✓' if github_found else '✗'}"
        )
    })


    # -----------------------------------------------------
    # 2. IMPORTANT RESUME SECTIONS - 30 POINTS
    # -----------------------------------------------------

    section_keywords = {

        "Education": [
            "education",
            "academic"
        ],

        "Experience": [
            "experience",
            "work experience",
            "employment"
        ],

        "Projects": [
            "projects",
            "project"
        ],

        "Skills": [
            "skills",
            "technical skills"
        ],

        "Summary / Objective": [
            "objective",
            "summary",
            "profile"
        ],

        "Certifications": [
            "certification",
            "certifications",
            "certificate"
        ]
    }


    sections_found = []

    for section, keywords in section_keywords.items():

        found = False

        for keyword in keywords:

            if keyword in text:

                found = True
                break

        if found:

            sections_found.append(section)


    section_score = min(
        len(sections_found) * 5,
        30
    )

    score += section_score


    checks.append({
        "name": "Resume Sections",
        "score": section_score,
        "max": 30,
        "details": (
            ", ".join(sections_found)
            if sections_found
            else "No standard sections detected"
        )
    })


    # -----------------------------------------------------
    # 3. RESUME LENGTH - 15 POINTS
    # -----------------------------------------------------

    if 300 <= word_count <= 900:

        length_score = 15
        length_message = (
            f"{word_count} words — good resume length."
        )

    elif 200 <= word_count < 300:

        length_score = 10
        length_message = (
            f"{word_count} words — slightly short."
        )

    elif 900 < word_count <= 1200:

        length_score = 10
        length_message = (
            f"{word_count} words — slightly long."
        )

    elif word_count < 200:

        length_score = 5
        length_message = (
            f"{word_count} words — resume may be too short."
        )

    else:

        length_score = 5
        length_message = (
            f"{word_count} words — resume may be too long."
        )


    score += length_score


    checks.append({
        "name": "Resume Length",
        "score": length_score,
        "max": 15,
        "details": length_message
    })


    # -----------------------------------------------------
    # 4. JOB KEYWORD MATCH - 25 POINTS
    # -----------------------------------------------------

    if required_skills:

        matched_keywords = []

        for skill in required_skills:

            if contains_skill(resume_text, skill):

                matched_keywords.append(skill)


        keyword_percentage = (
            len(matched_keywords)
            / len(required_skills)
        ) * 100


        keyword_score = round(
            (keyword_percentage / 100) * 25
        )

    else:

        matched_keywords = []
        keyword_score = 0
        keyword_percentage = 0


    score += keyword_score


    checks.append({
        "name": "Job Keyword Match",
        "score": keyword_score,
        "max": 25,
        "details": (
            f"{len(matched_keywords)} of "
            f"{len(required_skills)} relevant skills found."
        )
    })


    # -----------------------------------------------------
    # 5. BULLET / ACHIEVEMENT STYLE - 10 POINTS
    # -----------------------------------------------------

    bullet_lines = re.findall(
        r"(?m)^\s*[•●▪◦\-*]",
        resume_text
    )

    action_words = [
        "developed",
        "built",
        "created",
        "designed",
        "implemented",
        "developed",
        "managed",
        "optimized",
        "improved",
        "analyzed",
        "automated",
        "deployed",
        "engineered",
        "led",
        "achieved"
    ]


    action_word_count = 0

    for word in action_words:

        if word in text:

            action_word_count += 1


    quality_score = 0


    if len(bullet_lines) >= 3:

        quality_score += 5

    elif len(bullet_lines) >= 1:

        quality_score += 3


    if action_word_count >= 3:

        quality_score += 5

    elif action_word_count >= 1:

        quality_score += 3


    score += quality_score


    checks.append({
        "name": "Achievements & Bullet Points",
        "score": quality_score,
        "max": 10,
        "details": (
            f"{len(bullet_lines)} bullet points and "
            f"{action_word_count} action words detected."
        )
    })


    # -----------------------------------------------------
    # FINAL SCORE
    # -----------------------------------------------------

    score = min(score, 100)


    return score, checks, sections_found, word_count


# =========================================================
# UPLOAD RESUME
# =========================================================

uploaded_file = st.file_uploader(
    "📄 Upload your Resume",
    type=["pdf"]
)


# =========================================================
# MAIN ANALYSIS
# =========================================================

if uploaded_file is not None:

    # -----------------------------------------------------
    # EXTRACT PDF TEXT
    # -----------------------------------------------------

    pdf = pymupdf.open(
        stream=uploaded_file.read(),
        filetype="pdf"
    )

    resume_text = ""

    for page in pdf:

        resume_text += page.get_text()


    # -----------------------------------------------------
    # FIND ALL SKILLS
    # -----------------------------------------------------

    all_skills = set()

    for profile_skills in career_profiles.values():

        for skill in profile_skills:

            if contains_skill(resume_text, skill):

                all_skills.add(skill)


    # -----------------------------------------------------
    # SUCCESS MESSAGE
    # -----------------------------------------------------

    st.success(
        "Resume uploaded and analyzed successfully! ✅"
    )


    # =====================================================
    # RESUME QUALITY SECTION
    # =====================================================

    st.divider()

    st.header("📄 Resume Quality & ATS Analysis")


    # We initially analyze ATS structure.
    # Career skills will be included later.

    initial_ats_score, checks, sections_found, word_count = (
        analyze_resume_quality(
            resume_text,
            list(all_skills)
        )
    )


    # -----------------------------------------------------
    # SCORE CARDS
    # -----------------------------------------------------

    col1, col2, col3 = st.columns(3)


    with col1:

        st.metric(
            "ATS Compatibility",
            f"{initial_ats_score}%"
        )


    with col2:

        st.metric(
            "Word Count",
            word_count
        )


    with col3:

        st.metric(
            "Sections Found",
            len(sections_found)
        )


    st.progress(
        initial_ats_score
    )


    # -----------------------------------------------------
    # ATS EXPLANATION
    # -----------------------------------------------------

    if initial_ats_score >= 80:

        st.success(
            "🟢 Strong ATS-friendly structure."
        )

    elif initial_ats_score >= 60:

        st.warning(
            "🟡 Your resume has a reasonable structure, "
            "but there are areas that can be improved."
        )

    else:

        st.error(
            "🔴 Your resume needs improvement for ATS compatibility."
        )


    # -----------------------------------------------------
    # DETAILED CHECKS
    # -----------------------------------------------------

    st.subheader("🔎 ATS & Resume Checks")


    for check in checks:

        percentage = (
            check["score"] / check["max"]
        ) * 100


        if percentage >= 80:

            icon = "🟢"

        elif percentage >= 50:

            icon = "🟡"

        else:

            icon = "🔴"


        st.markdown(
            f"### {icon} {check['name']}"
        )


        st.write(
            f"**Score:** "
            f"{check['score']}/{check['max']}"
        )


        st.write(
            check["details"]
        )


    # =====================================================
    # IMPROVEMENT RECOMMENDATIONS
    # =====================================================

    st.subheader("💡 Resume Improvement Suggestions")


    suggestions = []


    if not re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        resume_text
    ):

        suggestions.append(
            "Add a professional email address."
        )


    if not re.search(
        r"(?:\+91[\s-]?)?[6-9]\d{9}",
        resume_text
    ):

        suggestions.append(
            "Add a valid phone number."
        )


    if "linkedin" not in normalize_text(resume_text):

        suggestions.append(
            "Add your LinkedIn profile."
        )


    if "github" not in normalize_text(resume_text):

        suggestions.append(
            "Add your GitHub profile if you have coding projects."
        )


    if "projects" not in normalize_text(resume_text):

        suggestions.append(
            "Add a Projects section with 2–3 relevant projects."
        )


    if "experience" not in normalize_text(resume_text):

        suggestions.append(
            "Add Experience/Internship information if applicable."
        )


    if word_count < 300:

        suggestions.append(
            "Your resume may be too short. Add meaningful projects, "
            "achievements and technical details."
        )


    if word_count > 900:

        suggestions.append(
            "Your resume may be too long. Remove unnecessary information "
            "and keep the most relevant achievements."
        )


    if not suggestions:

        st.success(
            "🎉 No major structural issues detected!"
        )

    else:

        for suggestion in suggestions:

            st.write(
                "• " + suggestion
            )


    # =====================================================
    # DETECTED SKILLS
    # =====================================================

    st.divider()

    st.header("🔍 Skills Detected in Your Resume")


    if all_skills:

        st.write(
            ", ".join(
                skill.title()
                for skill in sorted(all_skills)
            )
        )

    else:

        st.warning(
            "No recognized technical skills were detected."
        )


    # =====================================================
    # CAREER ANALYSIS
    # =====================================================

    if all_skills:

        st.divider()

        st.header("🎯 Career Profile Analysis")


        results = []


        # -------------------------------------------------
        # ANALYZE EVERY CAREER
        # -------------------------------------------------

        for profile, required_skills in career_profiles.items():

            matching = []

            missing = []


            for skill in required_skills:

                if skill in all_skills:

                    matching.append(skill)

                else:

                    missing.append(skill)


            percentage = (
                len(matching)
                / len(required_skills)
            ) * 100


            results.append({
                "profile": profile,
                "percentage": percentage,
                "matching": matching,
                "missing": missing
            })


        # -------------------------------------------------
        # SORT CAREERS
        # -------------------------------------------------

        results.sort(
            key=lambda x: x["percentage"],
            reverse=True
        )


        # =================================================
        # CAREER MATCH TABLE
        # =================================================

        st.subheader("🏆 Your Career Matches")


        for result in results:

            profile = result["profile"]

            percentage = result["percentage"]

            matching = result["matching"]

            missing = result["missing"]


            st.markdown(
                f"### 💼 {profile}"
            )


            col1, col2 = st.columns(2)


            with col1:

                st.metric(
                    "Career Readiness",
                    f"{percentage:.0f}%"
                )


            with col2:

                st.metric(
                    "Missing Skills",
                    len(missing)
                )


            st.progress(
                int(percentage)
            )


            # ---------------------------------------------
            # MATCHING SKILLS
            # ---------------------------------------------

            if matching:

                st.write(
                    "✅ **Skills you already have:** "
                    + ", ".join(
                        skill.title()
                        for skill in matching
                    )
                )


            # ---------------------------------------------
            # MISSING SKILLS
            # ---------------------------------------------

            if missing:

                st.write(
                    "❌ **Skills you need to learn:** "
                    + ", ".join(
                        skill.title()
                        for skill in missing
                    )
                )

            else:

                st.success(
                    "🎉 You have all the skills in this profile!"
                )


            st.divider()


        # =================================================
        # LEARNING ROADMAP
        # =================================================

        st.header("📚 Personalized Learning Roadmap")


        roadmap_skills = set()


        for result in results[:3]:

            for skill in result["missing"]:

                roadmap_skills.add(skill)


        if roadmap_skills:

            st.write(
                "Based on your strongest career matches, "
                "these skills should be your next learning targets:"
            )


            for index, skill in enumerate(
                sorted(roadmap_skills),
                start=1
            ):

                st.markdown(
                    f"### {index}. {skill.title()}"
                )


                recommendation = learning_resources.get(
                    skill,
                    f"Learn the fundamentals of {skill}."
                )


                st.write(
                    "💡 " + recommendation
                )


        else:

            st.success(
                "🎉 Your resume already covers the analyzed career profiles!"
            )


    # =====================================================
    # RAW RESUME TEXT
    # =====================================================

    with st.expander("📃 View Extracted Resume Text"):

        st.text_area(
            "Extracted text",
            resume_text,
            height=400
        )