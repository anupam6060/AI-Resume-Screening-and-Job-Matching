
import streamlit as st
import pandas as pd

from modules.batch_processor import process_multiple_resumes


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)



# ---------------- CUSTOM DESIGN ----------------



st.markdown("""
<style>

/* ===== GLOBAL THEME ===== */
.stApp {
    background: #F1F5F9 !important;
    color: #172B4D !important;
}

.block-container {
    max-width: 1350px;
    padding-top: 2rem;
}

/* ===== ALL TEXT ===== */
.stApp h1, .stApp h2, .stApp h3, .stApp h4,
.stApp p, .stApp label, .stApp li,
.stApp span, .stApp div,
.stMarkdown, .stMarkdown p {
    color: #172B4D !important;
}

/* ===== HEADINGS ===== */
.main-title, .section-title {
    color: #17365D !important;
    font-weight: 800 !important;
}

.main-title { font-size: 32px !important; }
.section-title { font-size: 21px !important; }

/* ===== INPUTS ===== */
.stApp textarea, .stApp input,
[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #172B4D !important;
    -webkit-text-fill-color: #172B4D !important;
    border-color: #94A3B8 !important;
}

.stApp textarea::placeholder {
    color: #64748B !important;
    -webkit-text-fill-color: #64748B !important;
}

/* ===== UPLOAD AREA ===== */
[data-testid="stFileUploader"] {
    background: #FFFFFF !important;
    border: 2px solid #2563EB !important;
    border-radius: 12px !important;
    padding: 15px !important;
}

[data-testid="stFileUploader"] * {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    opacity: 1 !important;
}
[data-testid="stFileUploader"] [data-testid="stFileUploaderFile"] {
    background: #FFFFFF !important;
    filter: contrast(1.3) !important;
}

[data-testid="stFileUploader"] [data-testid="stFileUploaderFile"] p {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    font-weight: 900 !important;
    opacity: 1 !important;
    text-shadow: none !important;
}
[data-testid="stFileUploader"] button,
[data-testid="stFileUploader"] button * {
    background-color: #17365D !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}
/* Make selected PDF names clearly visible */
[data-testid="stFileUploader"] [data-testid="stFileUploaderFileName"],
[data-testid="stFileUploader"] [data-testid="stFileUploaderFileName"] * {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    opacity: 1 !important;
    font-weight: 800 !important;
}

[data-testid="stFileUploader"] button {
    background: #17365D !important;
    color: #FFFFFF !important;
}

[data-testid="stFileUploader"] button * {
    color: #FFFFFF !important;
}

/* ===== BUTTONS ===== */
.stButton button, .stDownloadButton button {
    background: #17365D !important;
    color: #FFFFFF !important;
    border: 2px solid #17365D !important;
    border-radius: 8px !important;
}

.stButton button *, .stDownloadButton button * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.stButton button:hover, .stDownloadButton button:hover {
    background: #254F7D !important;
}

/* ===== ALERTS ===== */
[data-testid="stAlert"] {
    background: #E2E8F0 !important;
    border: 2px solid #64748B !important;
    border-radius: 10px !important;
}

[data-testid="stAlert"] * {
    color: #172B4D !important;
    -webkit-text-fill-color: #172B4D !important;
}

/* ===== METRICS ===== */
[data-testid="stMetric"] {
    background: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 12px !important;
    padding: 18px !important;
}

[data-testid="stMetric"] * {
    color: #17365D !important;
}

/* ===== TABS ===== */
.stTabs [data-baseweb="tab"] {
    background: #E2E8F0 !important;
}

.stTabs [data-baseweb="tab"] * {
    color: #17365D !important;
    -webkit-text-fill-color: #17365D !important;
    font-weight: 700 !important;
}

.stTabs [aria-selected="true"] {
    background: #FFFFFF !important;
    border-bottom: 3px solid #2563EB !important;
}

/* ===== TABLE ===== */
[data-testid="stDataFrame"] {
    background: #FFFFFF !important;
}

[data-testid="stDataFrame"] * {
    color: #172B4D !important;
}

/* ===== EXPANDERS ===== */
[data-testid="stExpander"] {
    background: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 10px !important;
}

[data-testid="stExpander"] summary * {
    color: #17365D !important;
}

/* ===== SIDEBAR ===== */
[data-testid="stSidebar"] {
    background: #E2EAF4 !important;
}

[data-testid="stSidebar"] * {
    color: #17365D !important;
}

/* ===== DIVIDER ===== */
.stApp hr {
    border-top: 2px solid #94A3B8 !important;
    opacity: 1 !important;
}
/* FIX: Uploaded Resume File Names */

[data-testid="stFileUploader"] section {
    background-color: #FFFFFF !important;
}

[data-testid="stFileUploader"] ul {
    background-color: #FFFFFF !important;
}
[data-testid="stFileUploader"] li {
    background-color: #DCEBFA !important;
    color: #000000 !important;
}

[data-testid="stFileUploader"] li p,
[data-testid="stFileUploader"] li span,
[data-testid="stFileUploader"] li div,
[data-testid="stFileUploader"] li small {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    opacity: 1 !important;
}

[data-testid="stFileUploader"] li svg {
    color: #000000 !important;
    fill: #000000 !important;
}
/* Original Uploaded File Names - Dark Text */

[data-testid="stFileUploader"] [data-testid="stFileUploaderFile"] {
    background-color: #FFFFFF !important;
    border: 2px solid #17365D !important;
}

[data-testid="stFileUploader"] [data-testid="stFileUploaderFile"] * {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    opacity: 1 !important;
}
/* Uploaded PDF file strip */
[data-testid="stFileUploader"] [data-testid="stFileUploaderFile"] {
    background-color: #DCEBFA !important;
    border: 2px solid #94A3B8 !important;
    border-radius: 8px !important;
}

[data-testid="stFileUploader"] [data-testid="stFileUploaderFile"] p,
[data-testid="stFileUploader"] [data-testid="stFileUploaderFile"] span {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    font-weight: 900 !important;
    opacity: 1 !important;
}
/* Original PDF filename visibility */

[data-testid="stFileUploaderFile"] {
    background-color: #DCEBFA !important;
    opacity: 1 !important;
    filter: none !important;
    border: 2px solid #64748B !important;
}

[data-testid="stFileUploaderFile"] * {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    opacity: 1 !important;
    font-weight: 800 !important;
}
[data-testid="stToolbar"] {
    background-color: #0B1F4D !important;
}

[data-testid="stToolbar"] button,
[data-testid="stToolbar"] button span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    font-weight: 700 !important;
}

/* ===== PREMIUM DASHBOARD DESIGN ===== */

/* Main dashboard background */
.stApp {
    background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 55%, #E2E8F0 100%) !important;
}

/* Main heading */
.main-title {
    color: #0B1F4D !important;
    font-size: 36px !important;
    font-weight: 900 !important;
    letter-spacing: 0.4px !important;
    text-align: center !important;
    padding: 12px 0 !important;
}

/* Section headings */
.section-title {
    color: #17365D !important;
    font-weight: 800 !important;
    border-left: 5px solid #2563EB;
    padding-left: 12px !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: #FFFFFF !important;
    border: 1px solid #BFDBFE !important;
    border-radius: 15px !important;
    padding: 20px !important;
    box-shadow: 0 4px 12px rgba(15, 35, 75, 0.10) !important;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

/* Buttons */
.stButton button, .stDownloadButton button {
    border-radius: 10px !important;
    font-weight: 800 !important;
    padding: 10px 18px !important;
    box-shadow: 0 3px 8px rgba(11, 31, 77, 0.18) !important;
}

/* Expanders */
[data-testid="stExpander"] {
    border-radius: 12px !important;
    box-shadow: 0 3px 10px rgba(15, 35, 75, 0.07) !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    border-right: 2px solid #BFDBFE !important;
}

/* Smooth section separation */
.stApp hr {
    border-color: #BFDBFE !important;
}

/* ===== NAVY BLUE SIDEBAR ===== */

section[data-testid="stSidebar"] {
    background-color: #0B1F4D !important;
}

section[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
}

section[data-testid="stSidebar"] hr {
    border-color: #526A91 !important;
}
div[data-testid="stAlert"] p {
    color: #17365D !important;
    font-weight: 600 !important;
}
div[data-testid="stAlert"] {
    background-color: #DCEBFA !important;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] div,
div[data-testid="stAlert"] span {
    color: #000000 !important;
    font-weight: 700 !important;
}
</style>
""", unsafe_allow_html=True)




# ---------------- SESSION STORAGE ----------------

if "results" not in st.session_state:
    st.session_state.results = []

if "processed_jd" not in st.session_state:
    st.session_state.processed_jd = ""

if "screening_done" not in st.session_state:
    st.session_state.screening_done = False

if "processed_files" not in st.session_state:
    st.session_state.processed_files = []


# ---------------- SIDEBAR ----------------

if "cutoff_value" not in st.session_state:
    st.session_state.cutoff_value = 70
def save_cutoff():
    st.session_state.cutoff_value = st.session_state.cutoff_slider
with st.sidebar:

    st.markdown(
        """
        <div style="text-align:center; padding:12px 0;">
            <h1 style="color:#0B1F4D; font-size:27px;">
                📄 ResumeAI
            </h1>
            <p style="color:#64748B; font-size:13px;">
                Multiple Resume Screening System
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### Navigation")

    page = st.radio(
        "Select Page",
        ["🏠 Dashboard", "🕘 History", "⚙️ Settings", "ℹ️ About"],
        label_visibility="collapsed"
    )

    st.divider()

    st.caption("AI Resume Screening System")




if page == "🕘 History":

    st.title("🕘 Screening History")
    st.caption("View your previous resume screening records.")

    history = st.session_state.get("screening_history", [])
    if st.button("🗑️ Clear All History", disabled=not history):
        st.session_state.screening_history = []
        st.rerun()

    if not history:
        st.markdown(
            """
            <div style="
                background-color: #DCEBFA;
                padding: 15px;
                border-radius: 8px;
                color: #000000;
                font-weight: bold;
                font-size: 17px;
            ">
                No screening records available yet.
            </div>
            """,
            unsafe_allow_html=True
        )

    else:
        st.markdown(
            f"**Total Screening Sessions: {len(history)}**"
        )

        for i, record in enumerate(reversed(history), 1):

            with st.expander(f"📋 Screening Session {i}", expanded=(i == 1)):

                st.markdown("### 📄 Uploaded Resumes")

                for file_info in record.get("files", []):
                    st.write(f"• {file_info[0]}")

                st.markdown("### 💼 Job Description")

                with st.expander("View Job Description"):
                    st.text(record.get("job_description", ""))

                st.markdown("### 📊 Candidate Results")

                results = record.get("results", [])

                for result in results:

                    st.markdown(f"#### 👤 {result.get('filename', 'Unknown Candidate')}")

                    col1, col2, col3 = st.columns(3)

                    with col1:
                        st.metric(
                            "Overall Score",
                            f"{result.get('overall_score', 0):.2f}%"
                        )

                    with col2:
                        st.metric(
                            "Text Similarity",
                            f"{result.get('similarity_score', 0):.2f}%"
                        )

                    with col3:
                        st.metric(
                            "Skills Match",
                            f"{result.get('skills', {}).get('match_percentage', 0)}%"
                        )

                    skills = result.get("skills", {})

                    st.markdown("**✅ Matched Skills**")
                    matched = skills.get("matched_skills", [])
                    st.write(", ".join(matched) if matched else "None")

                    st.markdown("**❌ Missing Skills**")
                    missing = skills.get("missing_skills", [])
                    st.write(", ".join(missing) if missing else "None")

                    st.markdown("---")

    st.stop()




if page == "⚙️ Settings":
    st.title("⚙️ Settings")
    st.subheader("Shortlisting Settings")

    cutoff = st.slider(
        "Minimum matching score (%)",
        min_value=0,
        max_value=100,
        value=st.session_state.cutoff_value,
        key="cutoff_slider",
        on_change=save_cutoff
    )

    st.caption(
        "Candidates meeting this score will be marked as shortlisted."
    )
    st.stop()


cutoff = st.session_state.get("cutoff_value", 70)

if page == "ℹ️ About":

    st.title("ℹ️ About ResumeAI")

    st.markdown(
        """
        ### AI-Based Multiple Resume Screening and Job Matching System

        ResumeAI is a resume screening application designed
        to compare multiple candidate resumes against a
        single job description.

        ### Key Features

        - Multiple PDF Resume Upload
        - Automatic Resume Text Extraction
        - Skills Matching and Missing Skills Detection
        - Education and Experience Matching
        - Candidate Ranking and Shortlisting
        - Overall Matching Score
        - Screening History
        - PDF and CSV Report Generation

        ### Technologies Used

        - Python
        - Streamlit
        - Pandas
        - NLTK
        - Scikit-learn
        - ReportLab

        ### Project Information

        **Project Type:** B.Tech Minor Project

        **Project Title:** AI-Based Multiple Resume Screening
        and Job Matching System
        """
    )
    st.markdown(
        """
        ### Project Objective

        To reduce manual resume screening effort by automatically
        analyzing, comparing, and ranking multiple candidates
        according to job requirements.
        """
    )
    st.stop()

# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">AI-Based Resume Screening & Job Matching</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Screen multiple resumes, compare candidate skills and rank applicants against one job description.</div>',
    unsafe_allow_html=True
)


# ---------------- INPUT SECTION ----------------

st.markdown(
    '<div class="section-title">1. Job Requirements</div>',
    unsafe_allow_html=True
)

job_description = st.text_area(
    "Enter Job Description",
    height=180,
    placeholder="Paste the complete job description here..."
)

st.markdown(
    '<div class="section-title">2. Upload Candidate Resumes</div>',
    unsafe_allow_html=True
)

uploaded_files = st.file_uploader(
    "Upload multiple PDF resumes",
    type=["pdf"],
    accept_multiple_files=True
)
if uploaded_files:
    st.markdown("### 📄 Uploaded Resumes")

    for file in uploaded_files:
        st.markdown(
            f"""
            <div style="
                background-color: #DCEBFA;
                border: 2px solid #64748B;
                border-radius: 8px;
                padding: 12px;
                margin-bottom: 8px;
                color: #000000 !important;
                font-size: 16px;
                font-weight: 800;
            ">
                <span style="color: #000000 !important;">
                    📄 {file.name}
                </span>
            </div>
            """,
            unsafe_allow_html=True
        )


current_files = [
    (file.name, file.size)
    for file in uploaded_files
] if uploaded_files else []

if uploaded_files:
    st.markdown(
        f"""
        <div style="background-color:#D1FAE5 !important;
                    color:#14532D !important;
                    border:2px solid #16A34A;
                    padding:12px;
                    border-radius:10px;
                    font-weight:bold;">
            {len(uploaded_files)} resume(s) selected.
        </div>
        """,
        unsafe_allow_html=True
    )
# Clear old results when inputs change

if st.session_state.screening_done and (
    st.session_state.processed_jd != job_description
    or st.session_state.processed_files != current_files
):
    st.session_state.results = []
    st.session_state.processed_jd = ""
    st.session_state.processed_files = []
    st.session_state.screening_done = False


process_button = st.button(
    "🚀 Start Resume Screening",
    use_container_width=True
)


# ---------------- PROCESS RESUMES ----------------

if process_button:

    if not job_description.strip():
        st.markdown(
            """
            <div style="background-color:#FEE2E2;
                        color:#991B1B !important;
                        border:2px solid #DC2626;
                        padding:12px;
                        border-radius:10px;
                        font-weight:bold;">
                Please enter a Job Description.
            </div>
            """,
            unsafe_allow_html=True
        )

    elif not uploaded_files:
        st.markdown(
            """
            <div style="background-color:#FEE2E2;
                        color:#991B1B !important;
                        border:2px solid #DC2626;
                        padding:12px;
                        border-radius:10px;
                        font-weight:bold;">
                Please upload at least one PDF resume.
            </div>
            """,
            unsafe_allow_html=True
        )

    else:
        try:
            with st.spinner("Extracting and analyzing resumes. Please wait..."):

                results = process_multiple_resumes(
                    uploaded_files,
                    job_description
                )

                st.session_state.results = results
                st.session_state.processed_jd = job_description
                st.session_state.processed_files = current_files
                st.session_state.screening_done = True
                if "screening_history" not in st.session_state:
                    st.session_state.screening_history = []

                st.session_state.screening_history.append({
                    "job_description": job_description,
                    "files": current_files.copy(),
                    "results": results.copy() if isinstance(results, list) else results
                })

            st.markdown("""
            <div style="
                background-color: #D1FAE5;
                color: #064E3B;
                border: 2px solid #059669;
                border-radius: 8px;
                padding: 12px;
                font-size: 17px;
                font-weight: 800;
                text-align: center;
            ">
                ✅ Resume screening completed successfully!
            </div>
            """, unsafe_allow_html=True)            

        except Exception as error:
            st.error(f"An error occurred: {error}")


# ---------------- DISPLAY RESULTS ----------------

results = st.session_state.results

if (
    results
    and st.session_state.screening_done
    and st.session_state.processed_jd == job_description
    and st.session_state.processed_files == current_files
):

    processed = [
        result for result in results
        if result["status"] == "Processed"
    ]

    failed = [
        result for result in results
        if result["status"] == "Failed"
    ]

    shortlisted = [
        result for result in processed
        if result["overall_score"] >= cutoff
    ]

    average_score = (
        sum(r["overall_score"] for r in processed) / len(processed)
        if processed else 0
    )

    st.divider()

    st.markdown(
        '<div class="section-title">3. Screening Overview</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Resumes", len(results))
    col2.metric("Successfully Processed", len(processed))
    col3.metric("Shortlisted", len(shortlisted))
    col4.metric("Average Score", f"{average_score:.2f}%")

    if failed:
        st.warning(
            f"{len(failed)} resume(s) could not be processed. "
            "Check the error details below."
        )

    # ---------------- TABS ----------------

    tab1, tab2, tab3, tab4 = st.tabs([
        "🏆 Candidate Ranking",
        "👤 Candidate Details",
        "📊 Skills Analysis",
        "📥 Reports"
    ])


    # ---------------- RANKING TAB ----------------

    with tab1:

        st.subheader("Candidate Ranking")

        if processed:

            table_data = []

            for rank, result in enumerate(processed, start=1):

                table_data.append({
                    "Rank": rank,
                    "Resume": result["filename"],
                    "Matching Score (%)": result["overall_score"],
                    "Skills Match (%)": result["skills"]["match_percentage"],
                    "Education": result["education_status"],
                    "Experience": result["experience_status"],
                    "Decision": (
                        "Shortlisted"
                        if result["overall_score"] >= cutoff
                        else "Not Shortlisted"
                    )
                })

            ranking_df = pd.DataFrame(table_data)

            st.dataframe(
                ranking_df,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No resumes were successfully processed.")


    # ---------------- CANDIDATE DETAILS TAB ----------------

    with tab2:

        st.subheader("Individual Candidate Analysis")

        if processed:

            candidate_names = [
                result["filename"] for result in processed
            ]

            selected_candidate = st.selectbox(
                "Select a candidate",
                candidate_names
            )

            candidate = next(
                result for result in processed
                if result["filename"] == selected_candidate
            )

            st.markdown(f"### {candidate['filename']}")

            score_col1, score_col2, score_col3 = st.columns(3)

            score_col1.metric(
                "Overall Score",
                f"{candidate['overall_score']}%"
            )

            score_col2.metric(
                "Text Similarity",
                f"{candidate['similarity_score']}%"
            )

            score_col3.metric(
                "Skills Match",
                f"{candidate['skills']['match_percentage']}%"
            )

            st.progress(
                min(candidate["overall_score"] / 100, 1.0)
            )

            st.markdown("#### Skills Analysis")

            matched = candidate["skills"]["matched_skills"]
            missing = candidate["skills"]["missing_skills"]

            left, right = st.columns(2)

            
            with left:
                matched_items = "".join(
                    f"<li style='color:#166534; margin:8px 0;'>✓ {skill.title()}</li>"
                    for skill in matched
                )

                if not matched_items:
                    matched_items = "<li style='color:#166534;'>No matched skills found.</li>"

                st.markdown(f"""
                <div style="
                    background-color:#DCFCE7;
                    border:2px solid #16A34A;
                    border-radius:12px;
                    padding:16px;
                    min-height:150px;
                ">
                    <h4 style="color:#166534; margin-top:0;">
                        ✓ Matched Skills
                    </h4>
                    <ul style="padding-left:20px;">
                        {matched_items}
                    </ul>
                </div>
                """, unsafe_allow_html=True)


            with right:
                missing_items = "".join(
                    f"<li style='color:#991B1B; margin:8px 0;'>✗ {skill.title()}</li>"
                    for skill in missing
                )

                if not missing_items:
                    missing_items = "<li style='color:#991B1B;'>No missing required skills.</li>"

                st.markdown(f"""
                <div style="
                    background-color:#FEE2E2;
                    border:2px solid #DC2626;
                    border-radius:12px;
                    padding:16px;
                    min-height:150px;
                ">
                    <h4 style="color:#991B1B; margin-top:0;">
                        ✗ Missing Skills
                    </h4>
                    <ul style="padding-left:20px;">
                        {missing_items}
                    </ul>
                </div>
                """, unsafe_allow_html=True)


            st.markdown("#### Education & Experience")

            info1, info2 = st.columns(2)

            with info1:
                st.write(
                    "**Candidate Education:**",
                    candidate["candidate"]["resume_education"]
                )
                st.write(
                    "**Required Education:**",
                    candidate["candidate"]["required_education"]
                )
                st.write(
                    "**Education Status:**",
                    candidate["education_status"]
                )

            with info2:
                st.write(
                    "**Candidate Experience:**",
                    candidate["candidate"]["resume_experience"]
                )
                st.write(
                    "**Required Experience:**",
                    candidate["candidate"]["required_experience"]
                )
                st.write(
                    "**Experience Status:**",
                    candidate["experience_status"]
                )

            with st.expander("View Extracted Resume Text"):
                st.markdown(
                    f"""
                    <div style="
                        background-color: #FFFFFF;
                        color: #172B4D;
                        padding: 18px;
                        border: 1px solid #CBD5E1;
                        border-radius: 10px;
                        font-size: 14px;
                        line-height: 1.7;
                        white-space: pre-wrap;
                        overflow-wrap: anywhere;
                    ">{candidate["resume_text"]}</div>
                    """,
                    unsafe_allow_html=True
                )

        else:
            st.info("Candidate details will appear after screening.")


    # ---------------- SKILLS ANALYSIS TAB ----------------

    with tab3:

        st.subheader("Candidate Skills Comparison")

        if processed:

            for candidate in processed:

                with st.expander(candidate["filename"]):

                    st.write(
                        "**Matched:**",
                        ", ".join(candidate["skills"]["matched_skills"])
                        or "None"
                    )

                    st.write(
                        "**Missing:**",
                        ", ".join(candidate["skills"]["missing_skills"])
                        or "None"
                    )

                    st.write(
                        "**Resume Skills:**",
                        ", ".join(candidate["skills"]["resume_skills"])
                        or "None"
                    )

                    st.write(
                        "**Required Skills:**",
                        ", ".join(candidate["skills"]["required_skills"])
                        or "None"
                    )

        else:
            st.info("No skills data available.")


    # ---------------- REPORTS TAB ----------------

    with tab4:

        st.subheader("Download Screening Report")

        if processed:

            report_df = pd.DataFrame([
                {
                    "Rank": rank,
                    "Resume": candidate["filename"],
                    "Overall Score": candidate["overall_score"],
                    "Similarity Score": candidate["similarity_score"],
                    "Skills Match": candidate["skills"]["match_percentage"],
                    "Matched Skills": ", ".join(
                        candidate["skills"]["matched_skills"]
                    ),
                    "Missing Skills": ", ".join(
                        candidate["skills"]["missing_skills"]
                    ),
                    "Education Status": candidate["education_status"],
                    "Experience Status": candidate["experience_status"],
                    "Decision": (
                        "Shortlisted"
                        if candidate["overall_score"] >= cutoff
                        else "Not Shortlisted"
                    )
                }
                for rank, candidate in enumerate(processed, start=1)
            ])

            csv_data = report_df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="📥 Download Candidate Report (CSV)",
                data=csv_data,
                file_name="resume_screening_report.csv",
                mime="text/csv",
                use_container_width=True
            )

            st.caption(
                "The CSV report contains ranking, matching scores, "
                "skills and education/experience status."
            )

            # PDF Report Download
            from io import BytesIO
            from xml.sax.saxutils import escape
            from reportlab.lib import colors
            from reportlab.lib.pagesizes import A4
            from reportlab.lib.styles import getSampleStyleSheet
            from reportlab.lib.units import mm
            from reportlab.platypus import (
                SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
            )

            pdf_buffer = BytesIO()

            pdf = SimpleDocTemplate(
                pdf_buffer,
                pagesize=A4,
                rightMargin=20 * mm,
                leftMargin=20 * mm,
                topMargin=20 * mm,
                bottomMargin=20 * mm
            )

            styles = getSampleStyleSheet()
            elements = []

            elements.append(
                Paragraph("Resume Screening Report", styles["Title"])
            )
            elements.append(Spacer(1, 15))

            elements.append(
                Paragraph(
                    "AI-Based Multiple Resume Screening and Job Matching System",
                    styles["Normal"]
                )
            )
            elements.append(Spacer(1, 20))

            for _, row in report_df.iterrows():

                elements.append(
                    Paragraph(
                        f"Rank {escape(str(row['Rank']))}: "
                        f"{escape(str(row['Resume']))}",
                        styles["Heading2"]
                    )
                )

                data = [
                    ["Candidate Detail", "Result"],
                    ["Overall Score", str(row["Overall Score"]) + "%"],
                    ["Similarity Score", str(row["Similarity Score"]) + "%"],
                    ["Skills Match", str(row["Skills Match"]) + "%"],
                    ["Matched Skills", str(row["Matched Skills"]) or "None"],
                    ["Missing Skills", str(row["Missing Skills"]) or "None"],
                    ["Education Status", str(row["Education Status"])],
                    ["Experience Status", str(row["Experience Status"])],
                    ["Decision", str(row["Decision"])]
                ]

                table = Table(data, colWidths=[45 * mm, 115 * mm])

                table.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0B1F4D")),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("FONTNAME", (0, 1), (0, -1), "Helvetica-Bold"),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                    ("BACKGROUND", (0, 1), (0, -1), colors.HexColor("#DBEAFE")),
                    ("PADDING", (0, 0), (-1, -1), 7),
                    ("VALIGN", (0, 0), (-1, -1), "TOP")
                ]))

                elements.append(table)
                elements.append(Spacer(1, 20))

            pdf.build(elements)
            pdf_buffer.seek(0)

            st.download_button(
                label="📄 Download Candidate Report (PDF)",
                data=pdf_buffer.getvalue(),
                file_name="resume_screening_report.pdf",
                mime="application/pdf",
                use_container_width=True
            )

        else:
            st.info("No report is available yet.")


    # ---------------- FAILED RESUMES ----------------

    if failed:

        st.divider()
        st.subheader("Failed Resume Details")

        for result in failed:

            with st.expander(result["filename"]):
                st.error(result["error"])


else:

    st.divider()

    st.markdown(
        """
        <div style="
            background-color: #DBEAFE;
            color: #1E3A8A !important;
            border: 2px solid #2563EB;
            border-radius: 10px;
            padding: 16px;
            font-size: 15px;
            font-weight: 600;
        ">
            Your screening results will appear here after you enter
            a Job Description and upload resumes.
        </div>
        """,
        unsafe_allow_html=True
    )


# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "AI-Based Multiple Resume Screening and Job Matching System | "
    "B.Tech Minor Project"
)
