"""
====================================================
BridgeFi AI
Main Streamlit Application
====================================================
"""

# ====================================================
# IMPORTS
# ====================================================

import streamlit as st

from utils.helpers import read_pdf, read_image
from utils.gemma import ask_gemma, ask_raw
from utils.prompts import analysis_prompt, chat_prompt
from utils.parser import parse_analysis
from utils.translator import translate
from utils.tts import text_to_speech


# ====================================================
# PAGE CONFIG
# ====================================================

st.set_page_config(
    page_title="BridgeFi AI",
    page_icon="🌍",
    layout="wide"
)

# ====================================================
# SESSION STATE
# ====================================================

if "document_text" not in st.session_state:
    st.session_state.document_text = ""

if "analysis" not in st.session_state:
    st.session_state.analysis = None

if "translated_text" not in st.session_state:
    st.session_state.translated_text = ""

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ====================================================
# HEADER
# ====================================================

st.title("🌍 BridgeFi AI")

st.caption(
    "Breaking Financial Barriers with Gemma"
)

st.divider()

# ====================================================
# SIDEBAR
# ====================================================

with st.sidebar:

    st.header("📂 Input")

    input_method = st.radio(
        "Choose Input Method",
        [
            "📷 Image",
            "📄 PDF",
            "📝 Text"
        ]
    )

    st.divider()

    st.header("🌍 Translation")

    language = st.selectbox(
        "Output Language",
        [
            "English",
            "Yoruba",
            "Hausa",
            "Igbo"
        ]
    )

# ====================================================
# IMAGE INPUT
# ====================================================

if input_method == "📷 Image":

    uploaded_image = st.file_uploader(
        "Upload Image",
        type=[
            "png",
            "jpg",
            "jpeg"
        ]
    )

    if uploaded_image:

        image, text = read_image(uploaded_image)

        st.image(
            image,
            use_container_width=True
        )

        st.session_state.document_text = text

# ====================================================
# PDF INPUT
# ====================================================

elif input_method == "📄 PDF":

    uploaded_pdf = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    if uploaded_pdf:

        with st.spinner("Reading PDF..."):

            text = read_pdf(uploaded_pdf)

        st.session_state.document_text = text

# ====================================================
# TEXT INPUT
# ====================================================

else:

    text = st.text_area(
        "Paste Financial Document",
        height=300
    )

    st.session_state.document_text = text

# ====================================================
# DOCUMENT DISPLAY
# ====================================================

if st.session_state.document_text:

    st.subheader("📄 Document")

    st.text_area(
        "",
        st.session_state.document_text,
        height=220
    )

# ====================================================
# ANALYZE BUTTON
# ====================================================

if st.session_state.document_text:

    if st.button(
        "✨ Analyze with Gemma",
        use_container_width=True
    ):

        with st.spinner("Analyzing document..."):

            prompt = analysis_prompt(
                st.session_state.document_text
            )

            response = ask_gemma(prompt)

            st.session_state.analysis = parse_analysis(
                response
            )

            st.session_state.translated_text = ""

        st.success("Analysis Complete!")
# ====================================================
# DISPLAY ANALYSIS
# ====================================================

if st.session_state.analysis:

    analysis = st.session_state.analysis

    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        [
            "📝 Summary",
            "💡 Simple Explanation",
            "📌 Key Points",
            "⚠ Risk Flags",
            "🤖 Ask BridgeFi"
        ]
    )

    # ===============================================
    # SUMMARY TAB
    # ===============================================

    with tab1:

        st.subheader("Document Summary")

        st.write(analysis["summary"])

        if st.button("🌍 Translate Summary"):

            with st.spinner("Translating..."):

                st.session_state.translated_text = translate(
                    analysis["summary"],
                    language
                )

        if st.session_state.translated_text:

            st.divider()

            st.subheader(f"Translated ({language})")

            st.write(st.session_state.translated_text)

        if st.button("🔊 Listen to Summary"):

            audio = text_to_speech(
                analysis["summary"],
                language
            )

            st.audio(audio)

    # ===============================================
    # SIMPLE EXPLANATION
    # ===============================================

    with tab2:

        st.subheader("Plain Language")

        st.write(
            analysis["simple_explanation"]
        )

        if st.button("🌍 Translate Explanation"):

            with st.spinner("Translating..."):

                st.session_state.translated_text = translate(
                    analysis["simple_explanation"],
                    language
                )

        if st.session_state.translated_text:

            st.divider()

            st.subheader(f"Translated ({language})")

            st.write(st.session_state.translated_text)

        if st.button("🔊 Listen to Explanation"):

            audio = text_to_speech(
                analysis["simple_explanation"],
                language
            )

            st.audio(audio)

    # ===============================================
    # KEY POINTS
    # ===============================================

    with tab3:

        st.subheader("Important Points")

        for point in analysis["key_points"]:

            st.markdown(f"✅ {point}")
    # ===============================================
    # RISK FLAG
    # ===============================================
    
    with tab4:

        st.subheader("Potential Risks")

        for risk in analysis.get("risk_flags", []):

            st.warning(risk)


    # ===============================================
    # CHAT
    # ===============================================

    with tab5:

        st.subheader("Chat with your document")

        for message in st.session_state.chat_history:

            with st.chat_message(message["role"]):

                st.markdown(message["content"])

        question = st.chat_input(
            "Ask anything about this document..."
        )

        if question:

            st.session_state.chat_history.append(
                {
                    "role": "user",
                    "content": question
                }
            )

            with st.chat_message("user"):

                st.markdown(question)

            with st.chat_message("assistant"):

                with st.spinner("BridgeFi is thinking..."):

                    prompt = chat_prompt(
                        st.session_state.document_text,
                        question
                    )

                    answer = ask_raw(prompt)

                    st.markdown(answer)

            st.session_state.chat_history.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )

# ====================================================
# FOOTER
# ====================================================

st.divider()

st.caption(
    "Powered by Gemma • Built for the Google Gemma Hackathon • Supporting SDG 10: Reduced Inequalities"
)
