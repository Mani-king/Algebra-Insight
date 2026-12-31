
import streamlit as st

from app.agents.rag_agent import ask_agent
from app.agents.tools import (
    analyze_algebra_steps,
    verify_solution,
    generate_practice
)


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Algebra Insight | AI Learning Platform",
    page_icon="🧮",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# SESSION STATE
# =====================================================

defaults = {
    "equation": "2(x+3)=14",
    "steps": "2(x+3)=14\n2x+3=14\n2x=11\nx=5.5",
    "answer": "x=5.5",
    "analysis": None,
    "explanation": None,
    "practice": None,
    "active_page": "Dashboard"
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =====================================================
# CUSTOM DESIGN SYSTEM
# =====================================================

st.markdown("""
<style>

/* GLOBAL */

.stApp {
    background: #f5f7fc;
    color: #172033;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: #101a32;
    border-right: 1px solid #263653;
}

section[data-testid="stSidebar"] * {
    color: #e8eefc !important;
}

section[data-testid="stSidebar"] .stRadio label {
    padding: 8px 5px;
}

/* HERO */

.hero {
    background: linear-gradient(120deg, #101a32 0%, #1d3973 55%, #315edb 100%);
    border-radius: 22px;
    padding: 42px 40px;
    color: white;
    margin-bottom: 26px;
    box-shadow: 0 12px 35px rgba(30, 64, 175, 0.15);
}

.hero h1 {
    color: white;
    font-size: 39px;
    font-weight: 800;
    letter-spacing: -1.5px;
    margin-bottom: 10px;
}

.hero p {
    color: #dce7ff;
    font-size: 16px;
    max-width: 680px;
    line-height: 1.7;
}

.hero-tag {
    display: inline-block;
    background: rgba(255,255,255,0.13);
    color: #dbeafe;
    padding: 7px 14px;
    border-radius: 30px;
    font-size: 12px;
    font-weight: 700;
    margin-bottom: 16px;
}

/* SECTION HEADINGS */

.section-title {
    font-size: 23px;
    font-weight: 750;
    color: #172033;
    margin-top: 20px;
    margin-bottom: 6px;
}

.section-subtitle {
    color: #64748b;
    font-size: 14px;
    margin-bottom: 20px;
}

/* CARDS */

.metric-card {
    background: white;
    border: 1px solid #e5eaf3;
    border-radius: 16px;
    padding: 20px;
    min-height: 115px;
    box-shadow: 0 3px 12px rgba(15,23,42,0.03);
}

.metric-label {
    font-size: 12px;
    color: #64748b;
    font-weight: 650;
    text-transform: uppercase;
    letter-spacing: 0.6px;
}

.metric-value {
    font-size: 25px;
    font-weight: 800;
    color: #172554;
    margin-top: 10px;
}

/* DEMO CARDS */

.demo-card {
    background: white;
    border: 1px solid #e5eaf3;
    border-radius: 16px;
    padding: 21px;
    min-height: 180px;
}

.demo-card h3 {
    font-size: 17px;
    color: #172554;
}

.demo-card p {
    color: #64748b;
    font-size: 13px;
    line-height: 1.6;
}

/* INPUTS */

.stTextInput input,
.stTextArea textarea {
    background: white !important;
    border: 1px solid #dce3ef !important;
    border-radius: 10px !important;
    color: #172033 !important;
}

.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: #3569df !important;
    box-shadow: 0 0 0 1px #3569df !important;
}

/* BUTTONS */

.stButton > button {
    border-radius: 10px;
    font-weight: 650;
    min-height: 43px;
    border: 1px solid #dce3ef;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    border-color: #3569df;
    color: #2457c5;
}

/* PRIMARY BUTTON */

.stButton > button[kind="primary"] {
    background: linear-gradient(100deg, #2457c5, #3977ed);
    color: white;
    border: none;
}

/* RESULT PANEL */

.diagnosis-card {
    background: #fff;
    border: 1px solid #e2e8f0;
    border-left: 5px solid #e05252;
    border-radius: 14px;
    padding: 24px;
    margin: 15px 0;
}

.diagnosis-card h3 {
    color: #172554;
    font-size: 20px;
}

.diagnosis-card p {
    color: #475569;
    line-height: 1.7;
}

.info-card {
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    border-radius: 14px;
    padding: 20px;
}

.success-card {
    background: #ecfdf5;
    border: 1px solid #a7f3d0;
    border-radius: 14px;
    padding: 20px;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #94a3b8;
    font-size: 12px;
    padding: 35px 0 10px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("""
    <div style="padding:15px 5px 25px;">
        <div style="font-size:35px;">🧮</div>
        <div style="font-size:23px;font-weight:800;color:white;">
            Algebra Insight
        </div>
        <div style="font-size:11px;color:#9fb3d9;">
            INTELLIGENT LEARNING PLATFORM
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### WORKSPACE")

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "How It Works",
            "About Project"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### PLATFORM FEATURES")

    st.markdown("""
    <div style="line-height:2.2;font-size:13px;">
    🔍 Step Analysis<br>
    🧠 Misconception Detection<br>
    🤖 AI Tutor<br>
    📚 Knowledge Retrieval<br>
    🎯 Personalized Practice<br>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("""
    <div style="background:#1b2b4b;padding:15px;border-radius:12px;">
        <div style="font-size:12px;color:#a9bddf;">
            POWERED BY
        </div>
        <div style="font-size:13px;font-weight:650;color:white;">
            Python · SymPy · LangChain
        </div>
        <div style="font-size:12px;color:#a9bddf;">
            OpenRouter · ChromaDB
        </div>
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# DASHBOARD
# =====================================================

if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <div class="hero-tag">✦ AI-POWERED PERSONALIZED LEARNING</div>
        <h1>Understand the WHY<br>Behind Every Mistake.</h1>
        <p>
        Every wrong answer tells a story. Discover the thinking
        behind mathematical mistakes and build stronger
        problem-solving skills with your intelligent AI tutor.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # ---------------------------------------------
    # OVERVIEW CARDS
    # ---------------------------------------------

    st.markdown('<div class="section-title">Your Learning Workspace</div>',
                unsafe_allow_html=True)

    st.markdown(
        '<div class="section-subtitle">Analyze, understand and improve your algebra skills.</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">ANALYSIS ENGINE</div>
            <div class="metric-value">SymPy ✓</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">AI TUTOR</div>
            <div class="metric-value">Active</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">LEARNING MODE</div>
            <div class="metric-value">Personalized</div>
        </div>
        """, unsafe_allow_html=True)

    # ---------------------------------------------
    # DEMONSTRATION
    # ---------------------------------------------

    st.markdown('<div class="section-title">See the Difference</div>',
                unsafe_allow_html=True)

    st.markdown(
        '<div class="section-subtitle">Two students. Same equation. Same wrong answer. Different misconceptions.</div>',
        unsafe_allow_html=True
    )

    d1, d2 = st.columns(2)

    with d1:

        st.markdown("""
        <div class="demo-card">
            <h3>👨‍🎓 Student A</h3>
            <p>Distributive Property Error</p>
            <div style="font-size:15px;line-height:2;color:#334155;">
                2(x + 3) = 14<br>
                2x + 3 = 14<br>
                2x = 11<br>
                <b style="color:#dc5252;">x = 5.5</b>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Explore Student A", use_container_width=True):

            st.session_state.equation = "2(x+3)=14"
            st.session_state.steps = (
                "2(x+3)=14\n"
                "2x+3=14\n"
                "2x=11\n"
                "x=5.5"
            )
            st.session_state.answer = "x=5.5"
            st.session_state.analysis = None
            st.session_state.explanation = None
            st.session_state.practice = None
            st.rerun()

    with d2:

        st.markdown("""
        <div class="demo-card">
            <h3>👩‍🎓 Student B</h3>
            <p>Incorrect Inverse Operation</p>
            <div style="font-size:15px;line-height:2;color:#334155;">
                2(x + 3) = 14<br>
                2x + 6 = 14<br>
                2x = 11<br>
                <b style="color:#dc5252;">x = 5.5</b>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Explore Student B", use_container_width=True):

            st.session_state.equation = "2(x+3)=14"
            st.session_state.steps = (
                "2(x+3)=14\n"
                "2x+6=14\n"
                "2x=11\n"
                "x=5.5"
            )
            st.session_state.answer = "x=5.5"
            st.session_state.analysis = None
            st.session_state.explanation = None
            st.session_state.practice = None
            st.rerun()

    # ---------------------------------------------
    # INPUT WORKSPACE
    # ---------------------------------------------

    st.markdown('<div class="section-title">Your Algebra Workspace</div>',
                unsafe_allow_html=True)

    st.markdown(
        '<div class="section-subtitle">Enter your solution and let Algebra Insight investigate your reasoning.</div>',
        unsafe_allow_html=True
    )

    with st.container(border=True):

        st.markdown("#### 📝 Problem Details")

        equation = st.text_input(
            "Original Equation",
            key="equation",
            placeholder="Example: 2(x+3)=14"
        )

        answer = st.text_input(
            "Your Final Answer",
            key="answer",
            placeholder="Example: x=4"
        )

        steps = st.text_area(
            "Your Working Steps",
            key="steps",
            height=180,
            placeholder="Enter each mathematical step on a new line..."
        )

        st.caption(
            "Supported notation: 2x, 2(x+3), x^2 and standard algebraic equations."
        )

        analyze = st.button(
            "✦ Analyze My Solution",
            type="primary",
            use_container_width=True
        )

    # ---------------------------------------------
    # ANALYSIS
    # ---------------------------------------------

    if analyze:

        if not equation.strip() or not steps.strip():

            st.warning("Please enter your equation and working steps.")

        else:

            with st.spinner("Investigating your mathematical reasoning..."):

                try:

                    st.session_state.analysis = analyze_algebra_steps.invoke({
                        "equation": equation,
                        "steps": steps
                    })

                    st.session_state.explanation = None
                    st.session_state.practice = None

                except Exception as error:

                    st.error(f"Analysis error: {error}")

    # ---------------------------------------------
    # DIAGNOSIS DISPLAY
    # ---------------------------------------------

    if st.session_state.analysis:

        result = st.session_state.analysis

        st.divider()

        st.markdown(
            '<div class="section-title">🧠 Learning Diagnosis</div>',
            unsafe_allow_html=True
        )

        if "FIRST ERROR DETECTED" in result:

            st.markdown(
                f"""
                <div class="diagnosis-card">
                    <h3>⚠️ First Incorrect Transformation</h3>
                    <p>{result.replace(chr(10), '<br>')}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

        elif "All submitted steps" in result:

            st.success(result)

        else:

            st.warning(result)

        # -----------------------------------------
        # ANSWER VERIFICATION
        # -----------------------------------------

        st.markdown("### ✓ Answer Verification")

        if answer.strip():

            try:

                verification = verify_solution.invoke({
                    "equation": equation,
                    "answer": answer
                })

                if "CORRECT ANSWER" in verification:
                    st.success(verification)
                else:
                    st.error(verification)

            except Exception as error:

                st.error(f"Verification error: {error}")

        # -----------------------------------------
        # AI TUTOR
        # -----------------------------------------

        st.divider()

        st.markdown("### 🤖 Your Personal AI Tutor")

        if st.button(
            "Generate Personalized Explanation",
            use_container_width=True
        ):

            prompt = f"""
            You are Algebra Insight, an expert algebra tutor.

            Original equation:
            {equation}

            Student working:
            {steps}

            Verified mathematical analysis:
            {result}

            Teach the student in simple language.

            Explain:
            1. Their first incorrect step.
            2. Why it is incorrect.
            3. The correct transformation.
            4. How to avoid this mistake.

            Do not contradict the mathematical analysis.
            Treat the misconception as a likely explanation.
            """

            with st.spinner("Your AI tutor is preparing an explanation..."):

                st.session_state.explanation = ask_agent(prompt)

        if st.session_state.explanation:

            with st.container(border=True):
                st.markdown(st.session_state.explanation)

        # -----------------------------------------
        # PRACTICE
        # -----------------------------------------

        st.divider()

        st.markdown("### 🎯 Practice & Improve")

        if st.button(
            "Generate Personalized Practice",
            use_container_width=True
        ):

            st.session_state.practice = generate_practice.invoke({
                "misconception": result
            })

        if st.session_state.practice:

            with st.container(border=True):
                st.markdown(st.session_state.practice)


# =====================================================
# HOW IT WORKS
# =====================================================

elif page == "How It Works":

    st.markdown("""
    <div class="hero">
        <div class="hero-tag">BEHIND THE TECHNOLOGY</div>
        <h1>From Mistakes to Understanding.</h1>
        <p>
        An intelligent pipeline combines mathematical verification,
        knowledge retrieval and AI-powered teaching.
        </p>
    </div>
    """, unsafe_allow_html=True)

    stages = [
        (
            "01",
            "Student Input",
            "Students submit their original equation and working steps."
        ),
        (
            "02",
            "Mathematical Verification",
            "SymPy checks whether each transformation preserves the original solution."
        ),
        (
            "03",
            "Misconception Detection",
            "The first incorrect transformation is identified and classified."
        ),
        (
            "04",
            "Knowledge Retrieval",
            "RAG retrieves relevant learning material from educational documents."
        ),
        (
            "05",
            "AI Tutoring",
            "The AI tutor explains the error and teaches the correct approach."
        ),
        (
            "06",
            "Personalized Practice",
            "Targeted questions help students improve their understanding."
        )
    ]

    for number, title, description in stages:

        with st.container(border=True):

            col1, col2 = st.columns([1, 8])

            with col1:
                st.markdown(
                    f"<h2 style='color:#3977ed'>{number}</h2>",
                    unsafe_allow_html=True
                )

            with col2:
                st.markdown(f"### {title}")
                st.write(description)


# =====================================================
# ABOUT PROJECT
# =====================================================

elif page == "About Project":

    st.markdown("""
    <div class="hero">
        <div class="hero-tag">OUR MISSION</div>
        <h1>Every Mistake Has a Reason.</h1>
        <p>
        We want to transform mathematics education from
        answer checking into genuine understanding.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## The Problem")

    st.write("""
    Traditional mathematics assessment often focuses on whether
    an answer is right or wrong.

    But two students can arrive at the same incorrect answer
    through completely different misconceptions. If educators
    only see the final answer, the underlying problem may remain
    unresolved.
    """)

    st.markdown("## Our Solution")

    st.write("""
    Algebra Insight is an explainable AI-powered tutoring
    prototype that analyzes student working, identifies the
    first incorrect transformation and generates personalized
    learning support.
    """)

    st.markdown("## Technology Stack")

    tech1, tech2, tech3 = st.columns(3)

    with tech1:
        st.markdown("### Python")
        st.caption("Core programming")

        st.markdown("### SymPy")
        st.caption("Mathematical verification")

    with tech2:
        st.markdown("### LangChain")
        st.caption("Agent orchestration")

        st.markdown("### OpenRouter")
        st.caption("AI model access")

    with tech3:
        st.markdown("### ChromaDB")
        st.caption("Vector database")

        st.markdown("### Streamlit")
        st.caption("Interactive dashboard")


# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<div class="footer">
    ALGEBRA INSIGHT · INTELLIGENT MATHEMATICS LEARNING<br><br>
    Understand the mistake. Master the concept.
</div>
""", unsafe_allow_html=True)
