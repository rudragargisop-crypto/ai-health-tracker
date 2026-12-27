
import os
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import tensorflow as tf

from datetime import datetime

from data import (
    load_dataset,
    save_record
)

from model import (
    predict_demo_index,
    MODEL_PATH
)

from bot import health_bot_reply

from insights import generate_insights


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(

    page_title="AI Health Tracker",

    page_icon="💚",

    layout="wide",

    initial_sidebar_state="expanded"

)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""

<style>

.main {

    background-color: #f5f8fc;

}

h1 {

    color: #176b55;

}

h2 {

    color: #176b55;

}

div[data-testid="stMetric"] {

    background-color: white;

    padding: 15px;

    border-radius: 12px;

    border: 1px solid #e4e9ef;

}

</style>

""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.title("💚 AI-Based Health Tracker")

st.subheader(
    "Machine Learning and Personalized "
    "Wellness Insights"
)

st.info(

    "Educational demonstration using "
    "fictional lifestyle data. "
    "Not a medical application."

)


# ==========================================
# CHECK MODEL
# ==========================================

if not os.path.exists(MODEL_PATH):

    st.error(

        "Machine-learning model not found. "

        "Please run python model.py "
        "before starting the dashboard."

    )

    st.stop()


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("💚 HEALTH TRACKER")

st.sidebar.caption(
    "Educational AI Prototype"
)

page = st.sidebar.radio(

    "Navigation",

    [

        "Dashboard",

        "Trend Analysis",

        "Health Bot",

        "Reminders",

        "About Project"

    ]

)


# ==========================================
# DASHBOARD
# ==========================================

if page == "Dashboard":

    st.header("Your Lifestyle Dashboard")

    st.write(
        "Enter fictional demonstration "
        "information below."
    )

    # INPUT SECTION

    st.subheader("Lifestyle Information")

    col1, col2 = st.columns(2)

    with col1:

        steps = st.number_input(

            "Daily steps",

            min_value=0,

            max_value=50000,

            value=6000

        )

        sleep = st.number_input(

            "Sleep duration (hours)",

            min_value=0.0,

            max_value=24.0,

            value=8.0,

            step=0.5

        )

    with col2:

        water = st.number_input(

            "Water intake (cups)",

            min_value=0,

            max_value=30,

            value=6

        )

        activity = st.number_input(

            "Physical activity (minutes)",

            min_value=0,

            max_value=600,

            value=30

        )

    # ANALYSE BUTTON

    if st.button(

        "Analyse Sample Data",

        type="primary",

        use_container_width=True

    ):

        with st.spinner(
            "Processing demonstration data..."
        ):

            prediction = predict_demo_index(

                steps,

                sleep,

                water,

                activity

            )

        st.divider()

        st.subheader(
            "Machine Learning Result"
        )

        st.metric(

            "Illustrative Demonstration Index",

            f"{prediction:.2f}/100"

        )

        st.caption(

            "Artificial model output. "
            "Not a medical or clinical score."

        )

        # GENERAL INSIGHTS

        st.subheader(
            "Personalized Wellness Insights"
        )

        insights = generate_insights(

            steps,

            sleep,

            water,

            activity

        )

        for item in insights:

            st.markdown(

                f"**{item['category']}**: "
                f"{item['message']}"

            )

        # SAVE RECORD BUTTON

        if st.button("Save Demonstration Record"):

            saved = save_record(

                steps,

                sleep,

                water,

                activity

            )

            st.success(
                "Demonstration record saved!"
            )

        # INPUT SUMMARY

        st.subheader("Input Summary")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Steps",
            f"{steps:,}"
        )

        c2.metric(
            "Sleep",
            f"{sleep} hours"
        )

        c3.metric(
            "Water",
            f"{water} cups"
        )

        c4.metric(
            "Activity",
            f"{activity} min"
        )


# ==========================================
# TREND ANALYSIS
# ==========================================

elif page == "Trend Analysis":

    st.header("Lifestyle Trend Analysis")

    st.write(
        "Visualisation of fictional "
        "demonstration records."
    )

    df = load_dataset()

    # RECENT RECORDS

    recent = df.tail(30).copy()

    st.subheader("Dataset Overview")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Total Records",
        len(df)
    )

    c2.metric(
        "Average Steps",
        round(df["Steps"].mean())
    )

    c3.metric(
        "Average Sleep",
        f"{df['Sleep_Hours'].mean():.2f} hrs"
    )

    # ACTIVITY GRAPH

    st.subheader("Daily Activity Trend")

    fig, ax = plt.subplots(
        figsize=(10, 4)
    )

    sns.lineplot(

        data=recent,

        x=recent["Date"],

        y="Steps",

        marker="o",

        ax=ax

    )

    ax.set_title(
        "Daily Steps - Sample Data"
    )

    ax.set_xlabel("Date")

    ax.set_ylabel("Steps")

    plt.xticks(rotation=45)

    plt.tight_layout()

    st.pyplot(fig)

    plt.close(fig)

    # SLEEP GRAPH

    st.subheader("Sleep Duration Trend")

    fig, ax = plt.subplots(
        figsize=(10, 4)
    )

    sns.lineplot(

        data=recent,

        x=recent["Date"],

        y="Sleep_Hours",

        marker="o",

        ax=ax

    )

    ax.set_title(
        "Daily Sleep - Sample Data"
    )

    ax.set_xlabel("Date")

    ax.set_ylabel("Hours")

    plt.xticks(rotation=45)

    plt.tight_layout()

    st.pyplot(fig)

    plt.close(fig)

    # WATER GRAPH

    st.subheader("Hydration Trend")

    fig, ax = plt.subplots(
        figsize=(10, 4)
    )

    sns.barplot(

        data=recent,

        x="Date",

        y="Water_Cups",

        ax=ax

    )

    ax.set_title(
        "Sample Water Intake"
    )

    ax.set_xlabel("Date")

    ax.set_ylabel("Cups")

    plt.xticks(rotation=45)

    plt.tight_layout()

    st.pyplot(fig)

    plt.close(fig)

    # CORRELATION GRAPH

    st.subheader("Feature Correlation")

    numeric_data = df[

        [

            "Steps",

            "Sleep_Hours",

            "Water_Cups",

            "Activity_Minutes",

            "Demo_Index"

        ]

    ]

    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    sns.heatmap(

        numeric_data.corr(),

        annot=True,

        cmap="coolwarm",

        fmt=".2f",

        ax=ax

    )

    ax.set_title(
        "Sample Dataset Correlation"
    )

    st.pyplot(fig)

    plt.close(fig)

    st.caption(
        "All graphs represent fictional data. "
        "Correlation does not establish causation."
    )

    # DOWNLOAD DATA

    st.subheader("Download Dataset")

    csv_data = df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(

        label="Download CSV Dataset",

        data=csv_data,

        file_name="health_tracker_data.csv",

        mime="text/csv"

    )


# ==========================================
# HEALTH BOT
# ==========================================

elif page == "Health Bot":

    st.header("🤖 Health Assistant Bot")

    st.write(

        "Ask general educational questions "
        "about the project and everyday wellbeing."

    )

    if "chat_history" not in st.session_state:

        st.session_state.chat_history = []

    # DISPLAY OLD MESSAGES

    for message in st.session_state.chat_history:

        with st.chat_message(
            message["role"]
        ):

            st.write(
                message["content"]
            )

    # USER INPUT

    question = st.chat_input(
        "Ask the Health Bot..."
    )

    if question:

        st.session_state.chat_history.append({

            "role": "user",

            "content": question

        })

        response = health_bot_reply(
            question
        )

        st.session_state.chat_history.append({

            "role": "assistant",

            "content": response

        })

        st.rerun()

    # CLEAR CHAT

    if st.button("Clear Conversation"):

        st.session_state.chat_history = []

        st.rerun()


# ==========================================
# REMINDERS
# ==========================================

elif page == "Reminders":

    st.header("Daily Wellness Reminders")

    st.write(

        "Select reminders to mark them "
        "as reviewed during this session."

    )

    if "reminders" not in st.session_state:

        st.session_state.reminders = {

            "Water breaks": False,

            "Movement breaks": False,

            "Sleep routine": False,

            "Review sample activity": False

        }

    # REMINDER CHECKLIST

    for reminder in st.session_state.reminders:

        st.session_state.reminders[reminder] = (
            st.checkbox(

                reminder,

                value=st.session_state.reminders[
                    reminder
                ],

                key=f"reminder_{reminder}"

            )
        )

    completed = sum(
        st.session_state.reminders.values()
    )

    total = len(
        st.session_state.reminders
    )

    st.divider()

    st.subheader("Reminder Progress")

    st.progress(
        completed / total
    )

    st.write(
        f"{completed} out of {total} "
        "reminders marked as reviewed."
    )

    st.caption(

        "These are interactive checklist reminders, "
        "not background alarms or notifications."

    )


# ==========================================
# ABOUT PROJECT
# ==========================================

elif page == "About Project":

    st.header("About the Project")

    st.write("""

    The AI-Based Health Tracker is an educational
    Python application demonstrating the use of
    artificial intelligence and machine learning
    for processing fictional lifestyle data.

    """)

    st.subheader("Technologies Used")

    technologies = [

        "Python",

        "TensorFlow",

        "Keras",

        "Pandas",

        "NumPy",

        "Matplotlib",

        "Seaborn",

        "Streamlit"

    ]

    for technology in technologies:

        st.write("•", technology)

    st.subheader("Project Modules")

    st.write("""

    1. Lifestyle Data Generation

    2. Data Preprocessing

    3. Neural Network Training

    4. Demonstration Predictions

    5. Trend Visualisation

    6. Rule-Based Health Bot

    7. Interactive Reminders

    """)

    st.subheader("Limitations")

    st.warning("""

    This application is not a medical device.

    Its dataset and demonstration index are artificial.

    The chatbot is rule-based.

    It does not diagnose, predict or treat diseases.

    """)


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(

    "AI-Based Health Tracker | "
    "Python Machine Learning Project | "
    "Educational Prototype"

)
from bot import health_bot_reply