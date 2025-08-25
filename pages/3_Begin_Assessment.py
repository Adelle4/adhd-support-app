import streamlit as st
import pandas as pd
import random
from datetime import date

st.set_page_config(
    page_title="Begin Assessment",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ========================
# ENHANCED STYLING
# ========================
st.markdown(
    """
    <style>
    /* Import modern font */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');
    
    /* Apply font to all elements */
    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
    }
    
    /* 🔹 Remove Streamlit top white header/banner */
    header[data-testid="stHeader"] {
        background: transparent !important;
        height: 0rem;
    }
    header .stToolbar {
        display: none !important;
    }

    /* Content container styling */
    .main .block-container {
        background-color: rgba(255, 255, 255, 0.95);
        padding: 2rem;
        border-radius: 15px;
        margin: 1rem;
        max-width: 95%;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
    }

    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background-color: rgba(255, 140, 0, 0.1) !important;
    }

    /* Custom section headers */
    .section-header {
        background: linear-gradient(90deg, rgba(255,140,0,0.2) 0%, rgba(255,140,0,0.05) 100%);
        padding: 12px 20px;
        border-radius: 10px;
        border-left: 4px solid #FF8C00;
        margin: 25px 0 15px 0;
    }
    
    /* Custom button styling */
    .stButton > button {
        background: linear-gradient(135deg, #FF8C00 0%, #E67E00 100%);
        color: white;
        border: none;
        padding: 14px 28px;
        font-size: 18px;
        font-weight: 600;
        border-radius: 12px;
        transition: all 0.3s ease;
        width: 100%;
        margin-top: 20px;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(230, 126, 0, 0.3);
    }
    
    /* Custom slider styling */
    .stSlider > div > div > div {
        background: linear-gradient(90deg, #FF8C00 0%, #FFA500 100%);
    }
    
    /* Custom download button */
    .download-btn {
        background: linear-gradient(135deg, #4CAF50 0%, #45a049 100%) !important;
    }
    
    /* Prediction result cards */
    .prediction-card {
        padding: 20px;
        border-radius: 12px;
        margin: 20px 0;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    }
    
    .positive-result {
        background: linear-gradient(135deg, #FFE5E5 0%, #FFCCCC 100%);
        border-left: 5px solid #FF4B4B;
    }
    
    .negative-result {
        background: linear-gradient(135deg, #E8F5E9 0%, #C8E6C9 100%);
        border-left: 5px solid #4CAF50;
    }
    
    /* Recommendation list styling */
    .recommendation-list {
        background-color: rgba(255, 165, 0, 0.1);
        padding: 20px;
        border-radius: 12px;
        border-left: 4px solid #FF8C00;
    }
    
    .recommendation-list li {
        margin-bottom: 10px;
        padding-left: 5px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ========================
# HELPER FUNCTIONS
# ========================

# Age-based ADHD activity suggestions
def get_ADHD_activities(age):
    if age <= 6:
        return [
            "Play memory matching games with cards",
            "Simple jigsaw puzzles or building blocks",
            "Watch short, fun exercise or dance videos (2–5 min)",
            "Simple daily tasks: tidying toys, sorting colors/shapes",
            "Short guided breathing or calm-down exercises"
        ]
    elif 7 <= age <= 10:
        return [
            "Brain-training apps or online puzzle games",
            "Short focus/exercise videos (5–10 min)",
            "Structured tasks: organizing school supplies or daily schedule charts",
            "Practice short, timed attention tasks like 'spot the difference'",
            "Physical activity breaks: jumping jacks, stretching, or short walk"
        ]
    else:  # age > 10
        return [
            "Logic or memory puzzle games (Sudoku, memory apps)",
            "Exercise breaks and short focus videos (5–10 min)",
            "Daily planning tasks: making a to-do list, organizing homework",
            "Mindfulness exercises or guided focus activities",
            "Timed concentration games: completing a task in a set time"
        ]

# Simulated ADHD prediction
def predict_ADHD(input_df):
    # In reality you would load a trained ML model
    # For now we simulate with random
    return random.choice([0, 1])

# ========================
# STREAMLIT APP WITH ENHANCED UI
# ========================

st.markdown('<h1 style="color: #000000;">🧠 ADHD Assessment Tool</h1>', unsafe_allow_html=True)
st.markdown("Complete this assessment to evaluate potential ADHD tendencies based on behavioral observations.")

# Progress bar
progress_bar = st.progress(0)

# ------------------------
# Child Information
# ------------------------
st.markdown('<div class="section-header"><h3>👦 Child Information</h3></div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    child_name = st.text_input("Child's Name", placeholder="Enter full name")
with col2:
    child_class = st.text_input("Class/Grade", placeholder="e.g., Grade 3")

col3, col4 = st.columns(2)
with col3:
    child_age = st.number_input("Age", min_value=3, max_value=18, value=9, help="Select the child's current age")
with col4:
    test_date = st.date_input("Assessment Date", value=date.today())

progress_bar.progress(10)

# ------------------------
# Teacher Notes
# ------------------------
st.markdown('<div class="section-header"><h3>📝 Teacher\'s Observations</h3></div>', unsafe_allow_html=True)
teacher_notes = st.text_area(
    "Additional notes for parents:", 
    placeholder="Enter any behavioral observations, strengths, challenges, or specific concerns...",
    height=100
)

progress_bar.progress(20)

# ------------------------
# Behavioral Observations
# ------------------------
st.markdown('<div class="section-header"><h3>📊 Behavioral Assessment</h3></div>', unsafe_allow_html=True)
st.caption("Rate each behavior on a scale of 0 (Never) to 3 (Very Often)")

# Organize questions into categories with expanders
with st.expander("🏃 Hyperactivity & Impulsivity", expanded=True):
    col1, col2 = st.columns(2)
    with col1:
        Fidgeting = st.slider("🤲 Fidgeting", 0, 3, 2, help="Squirms in seat or fidgets with hands/feet")
        Difficulty_Staying_Seated = st.slider("🪑 Difficulty Staying Seated", 0, 3, 3, help="Leaves seat in classroom or other situations")
        Excessive_Talking = st.slider("🗣️ Excessive Talking", 0, 3, 3, help="Talks excessively without appropriate social constraints")
    with col2:
        Impulsive_Behavior = st.slider("⚡ Impulsive Behavior", 0, 3, 1, help="Acts without thinking about consequences")
        Restlessness = st.slider("🌀 Restlessness", 0, 3, 2, help="Seems to be always 'on the go' or driven by a motor")

progress_bar.progress(40)

with st.expander("👥 Social Interactions"):
    col1, col2 = st.columns(2)
    with col1:
        Interrupts_Others = st.slider("🙋 Interrupts Others", 0, 3, 2, help="Blurts out answers or interrupts conversations")
    with col2:
        Difficulty_Waiting_Turn = st.slider("⏳ Difficulty Waiting Turn", 0, 3, 3, help="Has trouble waiting for their turn in games or group situations")

progress_bar.progress(60)

with st.expander("🎯 Attention & Focus"):
    col1, col2 = st.columns(2)
    with col1:
        Difficulty_Sustaining_Attention = st.slider("👀 Difficulty Sustaining Attention", 0, 3, 2, help="Has trouble maintaining focus on tasks or activities")
        Does_Not_Listen = st.slider("🙉 Does Not Listen", 0, 3, 3, help="Seems not to listen when spoken to directly")
        Fails_To_Finish_Tasks = st.slider("📄 Fails To Finish Tasks", 0, 3, 1, help="Starts tasks but loses focus and doesn't complete them")
    with col2:
        Difficulty_Organizing_Work = st.slider("🗂️ Difficulty Organizing Work", 0, 3, 2, help="Has trouble organizing tasks and activities")
        Easily_Distracted_Attention = st.slider("🎯 Easily Distracted", 0, 3, 1, help="Is easily distracted by extraneous stimuli")
        Forgetful_in_Daily_Activities = st.slider("🧠 Forgetful in Daily Activities", 0, 3, 0, help="Is forgetful in daily activities")

progress_bar.progress(80)

with st.expander("🧠 Learning & Daily Habits"):
    col1, col2 = st.columns(2)
    with col1:
        Avoids_Task_Requires_Effort = st.slider("😓 Avoids Mental Effort Tasks", 0, 3, 1, help="Avoids or dislikes tasks requiring sustained mental effort")
        Loses_Things = st.slider("🧩 Loses Things", 0, 3, 2, help="Loses things necessary for tasks or activities")
        Careless_Mistakes = st.slider("📝 Careless Mistakes", 0, 3, 1, help="Makes careless mistakes in schoolwork or other activities")  # ADDED THIS SLIDER
    with col2:
        Daily_Phone_Usage_Hours = st.slider("📱 Daily Screen Time (Hours)", 0, 12, 1, help="Average daily time spent on phones/tablets/etc")
        Focus_Score_Video = st.slider("📺 Focus During Video Tasks", 0, 3, 3, help="Ability to maintain focus during video-based activities")
        Learning_Difficulties = st.slider("📚 Learning Difficulties", 0, 3, 0, help="Experiences challenges with academic learning")

progress_bar.progress(90)

with st.expander("🌞 Lifestyle Factors"):
    col1, col2 = st.columns(2)
    with col1:
        sleep_hours = st.slider("🛌 Average Sleep Hours", 0, 12, 9, help="Typical hours of sleep per night")
        Daily_Activity_Hours = st.slider("⚽ Daily Physical Activity Hours", 0, 10, 5, help="Time spent in physical exercise or active play")
    with col2:
        Daily_Walking_Running_Hours = st.slider("🚶 Daily Movement Hours", 0, 5, 1, help="Time spent walking, running, or general movement")
        Daily_Coffee_Tea_Consumption = st.slider("☕ Caffeine Consumption", 0, 5, 0, help="Daily servings of caffeinated drinks")

with st.expander("💭 Emotional Well-being"):
    Anxiety_Depression_Levels = st.slider("😔 Anxiety/Stress Levels", 0, 3, 3, help="Levels of anxiety, worry, or emotional distress")

progress_bar.progress(100)

# ========================
# FEATURES DICTIONARY - FIXED
# ========================
features = {
    "Sleep_Hours": sleep_hours,
    "Daily_Activity_Hours": Daily_Activity_Hours,
    "Fidgeting": Fidgeting,
    "Difficulty_Staying_Seated": Difficulty_Staying_Seated,
    "Excessive_Talking": Excessive_Talking,
    "Impulsive_Behavior": Impulsive_Behavior,
    "Interrupts_Others": Interrupts_Others,
    "Difficulty_Waiting_Turn": Difficulty_Waiting_Turn,
    "Easily_Distracted": Easily_Distracted_Attention,
    "Restlessness": Restlessness,
    "Acts_Before_Thinking": Impulsive_Behavior,
    "Careless_Mistakes": Careless_Mistakes,  # NOW DEFINED
    "Difficulty_Sustaining_Attention": Difficulty_Sustaining_Attention,
    "Does_Not_Listen": Does_Not_Listen,
    "Fails_To_Finish_Tasks": Fails_To_Finish_Tasks,
    "Difficulty_Organizing_Work": Difficulty_Organizing_Work,
    "Avoids_Task_Requires_Effort": Avoids_Task_Requires_Effort,
    "Loses_Things": Loses_Things,
    "Forgetful_in_Daily_Activities": Forgetful_in_Daily_Activities,
    "Daily_Phone_Usage_Hours": Daily_Phone_Usage_Hours,
    "Daily_Walking_Running_Hours": Daily_Walking_Running_Hours,
    "Difficulty_Organizing_Tasks": Difficulty_Organizing_Work,
    "Focus_Score_Video": Focus_Score_Video,
    "Daily_Coffee_Tea_Consumption": Daily_Coffee_Tea_Consumption,
    "Learning_Difficulties": Learning_Difficulties,
    "Anxiety_Depression_Levels": Anxiety_Depression_Levels
}

# ------------------------
# Prediction Button
# ------------------------
st.markdown("---")
st.markdown("### Ready to Analyze")

if st.button("🔍 Generate Comprehensive Report", use_container_width=True):
    with st.spinner("Analyzing behaviors and generating recommendations..."):
        input_df = pd.DataFrame([features])
        prediction = predict_ADHD(input_df)
        
        # Display results in a more visually appealing way
        if prediction == 0:
            st.markdown('<div class="prediction-card negative-result"><h3>✅ Assessment Results: No Significant ADHD Indicators Detected</h3></div>', unsafe_allow_html=True)
            st.balloons()
            recommendations = [
                "Maintain consistent daily routines and sleep schedule",
                "Encourage balanced time for study, play, and physical activity",
                "Continue to monitor and provide positive reinforcement for focused behavior"
            ]
        else:
            st.markdown('<div class="prediction-card positive-result"><h3>⚠️ Assessment Results: Potential ADHD Indicators Detected</h3></div>', unsafe_allow_html=True)
            recommendations = get_ADHD_activities(child_age)
            st.info("Note: This screening tool identifies potential indicators, but a formal diagnosis requires comprehensive evaluation by a healthcare professional.")

        # Enhanced recommendations display
        st.markdown("### 📋 Personalized Recommendations")
        st.markdown('<div class="recommendation-list"><ul>', unsafe_allow_html=True)
        for rec in recommendations:
            st.markdown(f"<li>{rec}</li>", unsafe_allow_html=True)
        st.markdown('</ul></div>', unsafe_allow_html=True)
        
        # Prepare Report DataFrame
        report_data = {
            "Child Name": [child_name],
            "Class": [child_class],
            "Age": [child_age],
            "Date": [test_date],
            "Prediction": ["No ADHD indicators" if prediction == 0 else "Potential ADHD indicators detected"],
            "Teacher Notes": [teacher_notes]
        }
        feature_df = pd.DataFrame([features])
        report_df = pd.concat([pd.DataFrame(report_data), feature_df], axis=1)

        # Download Report as CSV
        csv = report_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="📥 Download Full Assessment Report (CSV)",
            data=csv,
            file_name=f"ADHD_Assessment_Report_{child_name}.csv",
            mime="text/csv",
            use_container_width=True
        )

# Add footer
st.markdown("---")
st.caption("🔒 All assessment data is confidential and should be handled in accordance with privacy regulations. This tool is for screening purposes only and does not provide a formal diagnosis.")

# Footer
st.markdown("---")
st.caption("© 2025 ADHD Support App | For educational purposes only | Consult healthcare professionals for formal diagnosis")