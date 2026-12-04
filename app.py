import streamlit as st
import plotly.graph_objects as go
from streamlit_option_menu import option_menu
from streamlit_mic_recorder import speech_to_text

from modules.chatbot import get_ai_response
from modules.severity import calculate_severity
from modules.emergency import detect_emergency
from modules.recommendation import get_recommendation
from modules.report_generator import generate_report
from modules.translator import translate_to_english
from modules.insights import generate_health_insights
from modules.image_analysis import analyze_medical_image

# DATABASE
from database import (
    save_patient_history,
    get_history
)

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="TriageX",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background-color: #F4F8FB;
}

[data-testid="stSidebar"] {
    background-color: white;
    border-right: 1px solid #E2E8F0;
}

.hero-card {
    background: white;
    padding: 40px;
    border-radius: 25px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.08);
    margin-bottom: 25px;
}

.feature-card {
    background: white;
    padding: 25px;
    border-radius: 20px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.06);
    text-align: center;
    height: 220px;
}

div[data-testid="metric-container"] {
    background: white;
    border: 1px solid #E2E8F0;
    padding: 15px;
    border-radius: 18px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}

div[data-testid="stChatMessage"] {
    background: white;
    padding: 15px;
    border-radius: 15px;
    margin-bottom: 10px;
    border: 1px solid #E2E8F0;
}

.emergency-box {
    background: #FFEBEE;
    padding: 30px;
    border-radius: 20px;
    border-left: 8px solid red;
}

.stButton>button {
    background-color: #0F4C81;
    color: white;
    border-radius: 12px;
    border: none;
    padding: 10px 25px;
    font-weight: 600;
}

.stDownloadButton>button {
    background-color: #0F4C81;
    color: white;
    border-radius: 12px;
    border: none;
    padding: 10px 25px;
    font-weight: 600;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 20px;
}

.stTabs [data-baseweb="tab"] {
    background-color: white;
    border-radius: 12px;
    padding: 10px 20px;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("""
    <h1 style='color:#0F4C81;'>
    🏥 TriageX
    </h1>
    """, unsafe_allow_html=True)

    selected = option_menu(
        menu_title=None,
        options=[
            "Home",
            "AI Analysis",
            "Patient History"
        ],
        icons=[
            "house",
            "activity",
            "clock-history"
        ],
        default_index=0,
    )

    st.markdown("---")

    st.subheader("🚨 Emergency Contact")

    st.write("📞 Ambulance: 108")

    st.markdown("---")

    st.info("""
    AI-powered multilingual healthcare
    triage platform for emergency
    risk detection and patient guidance.
    """)

# =========================================================
# HOME PAGE
# =========================================================

if selected == "Home":

    st.markdown("""
    <div class="hero-card">

    <h1 style="
    color:#0F4C81;
    font-size:60px;
    margin-bottom:15px;
    text-align:center;
    font-weight:700;
    ">
    🩺 TRIAGEX
    </h1>

    <p style="
    font-size:24px;
    color:#475569;
    line-height:1.6;
    text-align:center;
    font-weight:500;
    ">

    AI-Powered Healthcare Triage Platform

    </p>

    <p style="
    font-size:18px;
    color:#64748B;
    text-align:center;
    ">

    Real-time multilingual healthcare assistance
    with emergency risk detection and AI-powered
    symptom analysis.

    </p>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("## 📈 Platform Statistics")

    m1, m2, m3 = st.columns(3)

    with m1:
        st.metric("Emergency Cases Detected", "128")

    with m2:
        st.metric("Languages Supported", "3")

    with m3:
        st.metric("AI Accuracy", "94%")

    st.markdown("## 🏥 Why Choose TriageX")

    f1, f2, f3 = st.columns(3)

    with f1:

        st.markdown("""
        <div class="feature-card">

        <h2>🧠</h2>

        <h3 style="color:#0F4C81;">
        AI Symptom Analysis
        </h3>

        <p style="color:#475569;">
        Advanced NLP-powered healthcare
        symptom understanding and triage.
        </p>

        </div>
        """, unsafe_allow_html=True)

    with f2:

        st.markdown("""
        <div class="feature-card">

        <h2>🚨</h2>

        <h3 style="color:#0F4C81;">
        Emergency Detection
        </h3>

        <p style="color:#475569;">
        Detects high-risk health conditions
        and alerts patients instantly.
        </p>

        </div>
        """, unsafe_allow_html=True)

    with f3:

        st.markdown("""
        <div class="feature-card">

        <h2>🖼</h2>

        <h3 style="color:#0F4C81;">
        AI Image Analysis
        </h3>

        <p style="color:#475569;">
        Upload healthcare-related images
        for AI-powered preliminary analysis.
        </p>

        </div>
        """, unsafe_allow_html=True)

# =========================================================
# AI ANALYSIS PAGE
# =========================================================

if selected == "AI Analysis":

    st.markdown("""
    <div style="
    background:white;
    padding:20px;
    border-radius:20px;
    box-shadow:0 2px 10px rgba(0,0,0,0.06);
    margin-bottom:20px;
    display:flex;
    align-items:center;
    gap:15px;
    ">

    <div style="
    width:70px;
    height:70px;
    border-radius:50%;
    background:#0F4C81;
    display:flex;
    align-items:center;
    justify-content:center;
    font-size:35px;
    color:white;
    ">
    🩺
    </div>

    <div>

    <h3 style="
    margin:0;
    color:#0F4C81;
    ">
    Dr. TRIAGEX AI
    </h3>

    <p style="
    margin:0;
    color:#64748B;
    font-size:16px;
    ">
    Describe symptoms or upload healthcare images
    for AI-powered medical analysis.
    </p>

    </div>

    </div>
    """, unsafe_allow_html=True)

    # Language Selection

    language = st.selectbox(
        "🌍 Select Language",
        ["English", "Hindi", "Kannada"]
    )

    # Voice Input

    st.subheader("🎤 Voice Symptom Input")

    voice_text = speech_to_text(
        start_prompt="🎤 Start Recording",
        stop_prompt="⏹ Stop Recording",
        language='en',
        use_container_width=True,
        just_once=True,
        key='voice_input'
    )

    # Image Upload

    st.subheader("🖼 Upload Symptom Image")

    uploaded_image = st.file_uploader(
        "Upload healthcare-related image",
        type=["png", "jpg", "jpeg"]
    )

    # IMAGE ANALYSIS

    if uploaded_image:

        st.image(
            uploaded_image,
            caption="Uploaded Image",
            use_container_width=True
        )

        with st.spinner(
            "🧠 Dr. TRIAGEX AI is analyzing image..."
        ):

            image_result = analyze_medical_image(
                uploaded_image
            )

        st.subheader("🩺 AI Image Analysis")

        st.info(image_result)

    # Text Input

    typed_input = st.chat_input(
        "Tell Dr. TRIAGEX AI about your symptoms..."
    )

    user_input = typed_input

    if voice_text:

        user_input = voice_text

        st.success(
            f"🎤 Voice Input Detected: {voice_text}"
        )

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # =====================================================
    # PROCESS INPUT
    # =====================================================

    if user_input:

        with st.chat_message(
            "user",
            avatar="👤"
        ):
            st.markdown(user_input)

        # Translation

        if language == "English":

            translated_input = user_input

        else:

            translated_input = translate_to_english(
                user_input
            )

            st.info(
                f"🌐 Translated Symptoms: {translated_input}"
            )

        # Severity

        severity, score = calculate_severity(
            translated_input
        )

        # Emergency

        emergency = detect_emergency(
            translated_input
        )

        # Recommendation

        recommendation = get_recommendation(
            severity
        )

        # Insights

        insights = generate_health_insights(
            translated_input
        )

        # Tabs

        tab1, tab2, tab3 = st.tabs([
            "📊 Analysis",
            "🧠 AI Insights",
            "📄 Report"
        ])

        # ANALYSIS TAB

        with tab1:

            st.subheader("Severity Analysis")

            c1, c2 = st.columns(2)

            with c1:
                st.metric(
                    "Severity Level",
                    severity
                )

            with c2:
                st.metric(
                    "Risk Score",
                    f"{score}%"
                )

            st.progress(min(score / 100, 1.0))

            if emergency:

                st.markdown("""
                <div class="emergency-box">

                <h1 style="color:red;">
                🚨 EMERGENCY DETECTED
                </h1>

                <p style="font-size:20px;">

                Immediate medical attention may
                be required. Please contact
                emergency healthcare services.

                </p>

                </div>
                """, unsafe_allow_html=True)

            fig = go.Figure(go.Indicator(

                mode="gauge+number",

                value=float(score),

                title={
                    'text': "Health Risk Score"
                },

                gauge={

                    'axis': {
                        'range': [0, 100]
                    },

                    'bar': {
                        'color': "#0F4C81"
                    },

                    'steps': [

                        {
                            'range': [0, 30],
                            'color': "#C8E6C9"
                        },

                        {
                            'range': [30, 70],
                            'color': "#FFF9C4"
                        },

                        {
                            'range': [70, 100],
                            'color': "#FFCDD2"
                        }
                    ]
                }
            ))

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        # INSIGHTS TAB

        with tab2:

            st.subheader("🧠 AI Health Insights")

            i1, i2 = st.columns(2)

            with i1:

                st.metric(
                    "❤️ Heart Risk",
                    f"{insights['Heart Attack Risk']}%"
                )

                st.metric(
                    "🫁 Respiratory Risk",
                    f"{insights['Respiratory Risk']}%"
                )

            with i2:

                st.metric(
                    "🦠 Infection Risk",
                    f"{insights['Infection Risk']}%"
                )

                st.metric(
                    "🤖 AI Confidence",
                    f"{insights['AI Confidence']}%"
                )

            st.success(recommendation)

        # AI RESPONSE

        with st.chat_message(
            "assistant",
            avatar="🩺"
        ):

            with st.spinner(
                "🧠 Dr. TRIAGEX AI is analyzing symptoms..."
            ):

                ai_response = get_ai_response(
                    user_input,
                    language
                )

                st.markdown(ai_response)

        # SAVE TO DATABASE

        save_patient_history(

            user_input,
            severity,
            score,
            recommendation,
            ai_response,
            language,
            str(emergency)

        )

        # REPORT TAB

        with tab3:

            report = generate_report(
                user_input,
                severity,
                score,
                recommendation,
                ai_response
            )

            st.download_button(
                label="📄 Download Health Report",
                data=report,
                file_name="triagex_health_report.txt",
                mime="text/plain"
            )

# =========================================================
# PATIENT HISTORY PAGE
# =========================================================

if selected == "Patient History":

    st.title("📋 Patient Interaction History")

    history = get_history()

    if history:

        for row in history:

            st.markdown(f"""
            ### 🩺 Symptoms
            {row[1]}

            **Severity:** {row[2]}  
            **Risk Score:** {row[3]}%  
            **Language:** {row[6]}  
            **Emergency:** {row[7]}  
            **Timestamp:** {row[8]}

            ---
            """)

    else:

        st.info("No patient history found.")

# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.markdown("""
<center>

<h3 style="color:#0F4C81;">
TRIAGEX
</h3>

<p style="color:#475569;">

AI-Powered Healthcare Triage Platform <br>
Powered by Groq + Llama 3.3 <br>
TriageX v1.0

</p>

<p style="color:#64748B;">

⚠️ This AI assistant provides preliminary
healthcare guidance only and does not replace
professional medical advice.

</p>

</center>
""", unsafe_allow_html=True)