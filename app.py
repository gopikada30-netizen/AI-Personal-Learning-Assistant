import streamlit as st
import PyPDF2
import pandas as pd
import matplotlib.pyplot as plt

from summarizer import generate_summary
from quiz_generator import generate_dynamic_quiz
from planner import create_study_plan
from adaptive_learning import learning_recommendation
from risk_predictor import predict_risk
from chatbot import answer_question
from database import create_database, save_score

# Create database
create_database()

# Title
st.title("AI Personal Learning Assistant")

# Student Details
student_name = st.text_input("Enter Student Name")
subject = st.text_input("Enter Subject")

# Upload PDF
uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    pdf_reader = PyPDF2.PdfReader(uploaded_file)

    text = ""

    for page in pdf_reader.pages:
        extracted_text = page.extract_text()

        if extracted_text:
            text += extracted_text

    st.success("PDF Uploaded Successfully!")

    # Extracted Text
    st.subheader("Extracted Text")
    st.write(text[:3000])

    # Summary
    st.subheader("Summary")

    if st.button("Generate Summary"):

        summary = generate_summary(text)

        st.success(summary)

    # Quiz Mode Selection
    st.subheader("Quiz Section")

    mode = st.radio(
        "Choose Mode",
        ["Practice", "Test"]
    )

    questions = generate_dynamic_quiz(text)

    score = 0

    for i, q in enumerate(questions):

        if mode == "Practice":

            answer = st.radio(
                q["question"],
                q["options"],
                key=f"practice_{i}"
            )

            if answer == q["options"][q["answer"]]:
                st.success("✅ Correct")

            else:
                st.error(
                    f"❌ Correct Answer: {q['options'][q['answer']]}"
                )

        else:

            answer = st.radio(
                q["question"],
                q["options"],
                key=f"test_{i}"
            )

            if answer == q["options"][q["answer"]]:
                score += 1

    # Test Submission
    if mode == "Test":

        if st.button("Submit Test"):

            save_score(
                student_name,
                subject,
                score
            )

            st.success(
                f"Your Score: {score}/{len(questions)}"
            )

    # Study Planner
    st.subheader("Study Planner")

    days = st.number_input(
        "Number of Study Days",
        min_value=1,
        max_value=30,
        value=7
    )

    if st.button("Create Study Plan"):

        plan = create_study_plan(
            subject,
            days
        )

        for day in plan:
            st.write(day)

    # Dashboard
    st.subheader("Progress Dashboard")

    st.metric(
        "Quiz Score",
        f"{score}/{len(questions)}"
    )

    st.metric(
        "Study Days",
        days
    )

    if score == len(questions):
        st.success("Excellent Performance! 🌟")

    elif score >= len(questions) / 2:
        st.warning("Good Performance 👍")

    else:
        st.error("Needs Improvement 📚")

    # Learning Recommendation
    st.subheader("Learning Recommendation")

    recommendation = learning_recommendation(
        score,
        len(questions)
    )

    st.info(recommendation)

    # Risk Predictor
    st.subheader("⚠️ Learning Risk Predictor")

    risk = predict_risk(
        score,
        len(questions)
    )

    st.warning(
        f"Learning Risk: {risk}"
    )

    # Chatbot
    st.subheader("🤖 Ask Questions From Notes")

    user_question = st.text_input(
        "Ask a Question"
    )

    if st.button("Get Answer"):

        response = answer_question(
            user_question,
            text
        )

        st.success(response)

    # Analytics
    st.subheader("📊 Performance Analytics")

    fig, ax = plt.subplots()

    ax.bar(
        ["Current Quiz"],
        [score]
    )

    ax.set_ylabel("Score")

    st.pyplot(fig)