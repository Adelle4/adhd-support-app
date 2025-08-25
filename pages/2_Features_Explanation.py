import streamlit as st
import base64

st.set_page_config(
    page_title="ADHD Support App",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load and encode the image
try:
    with open("image_idea3.jpg", "rb") as f:
        image_bytes = f.read()
    
    encoded_image = base64.b64encode(image_bytes).decode()
    
    # Set page background with original image
    st.markdown(
        f"""
        <style>
        /* Full-page background with original image */
        .stApp {{
            background-image: url("data:image/jpg;base64,{encoded_image}");
            background-size: cover;
            background-attachment: fixed;
            background-position: center;
        }}

        /* 🔹 Remove Streamlit top white header/banner */
        header[data-testid="stHeader"] {{
            background: transparent !important;
            height: 0rem;
        }}
        header .stToolbar {{
            display: none !important;
        }}

        /* Make content areas slightly transparent */
        .main .block-container {{
            background-color: rgba(255, 255, 255, 0.7);
            padding: 1rem;
            border-radius: 8px;
            margin: 0.5rem;
            max-width: 90%;
        }}
        
        /* Style the sidebar */
        section[data-testid="stSidebar"] {{
            background-color: rgba(0, 0, 0, 0.2) !important;
            backdrop-filter: blur(5px);
        }}
        
        /* Sidebar text */
        .stSidebar .stMarkdown {{
            color: white;
            font-weight: bold;
        }}
        
        .stSidebar h1, .stSidebar h2, .stSidebar h3 {{
            color: white !important;
        }}
        
        /* Orange transparent box styling */
        .custom-spacing {{
            display: inline-block;
            margin-top: 100px;
            padding: 15px 25px;
            background-color: rgba(255, 165, 0, 0.2);
            color: #0D1B2A;
            border-radius: 15px;
            text-align: left;
            border: 2px solid #FF8C00;
            font-weight: bold;
        }}
        
        .custom-spacing h3 {{
            color: #0D1B2A;
            margin-bottom: 15px;
            font-size: 24px;
        }}
        
        .custom-spacing p {{
            color: #0D1B2A;
            font-size: 18px;
            margin: 0;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )
    
except FileNotFoundError:
    st.error("Background image not found. Using default background.")
    st.markdown(
        """
        <style>
        .stApp {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        }

        header[data-testid="stHeader"] {
            background: transparent !important;
            height: 0rem;
        }
        header .stToolbar {
            display: none !important;
        }
        
        section[data-testid="stSidebar"] {
            background-color: rgba(255, 255, 255, 0.1) !important;
            backdrop-filter: blur(5px);
        }
        
        .stSidebar .stMarkdown {
            color: #0D1B2A;
            font-weight: bold;
        }
        
        .stSidebar h1, .stSidebar h2, .stSidebar h3 {
            color: #0D1B2A !important;
        }
        
        .custom-spacing {
            margin-top: 100px;
            padding: 25px;
            background-color: rgba(0, 0, 0, 0.3);
            color: #FF8C00;
            border-radius: 15px;
            text-align: center;
            border: 2px solid #FF8C00;
            font-weight: bold;
        }
        
        .custom-spacing h3 {
            color: #FF8C00;
            margin-bottom: 15px;
            font-size: 24px;
        }
        
        .custom-spacing p {
            color: #FF8C00;
            font-size: 18px;
            margin: 0;
        }
        </style>
        """,
        unsafe_allow_html=True
    )




# FEATURES EXPLANATION PAGE
# ========================
# FEATURES EXPLANATION PAGE - ENHANCED VERSION
# ========================

st.title("📊 Features Explanation")

st.markdown("""
<div style="background-color: rgba(255, 165, 0, 0.1); padding: 15px; border-radius: 10px; border-left: 5px solid #FF8C00;">
This page explains all the <strong>features (inputs)</strong> used in the ADHD prediction model.  
These features help teachers and specialists know <strong>what each value means</strong> and how it impacts predictions.
</div>
""", unsafe_allow_html=True)

# Create tabs for different categories
tab1, tab2, tab3, tab4 = st.tabs(["👶 Basic Info", "🧠 Behavioral", "🔍 Attention", "🌍 Lifestyle"])

with tab1:
    st.subheader("Basic Information", divider="orange")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("**Age** 🧒: The child's age in years.")
    with col2:
        st.info("**Sleep_Hours** 😴: Average hours of sleep per night.")
    with col3:
        st.info("**Daily_Activity_Hours** 🏃: Time spent on physical activities.")

with tab2:
    st.subheader("Behavioral Symptoms", divider="orange")
    st.markdown("These features reflect **core ADHD symptoms** like hyperactivity, impulsivity, and inattention.")
    
    # Use columns for better organization
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="feature-card">
        <strong>Fidgeting</strong> 🙆: Constant movement or inability to stay still.
        </div>
        <div class="feature-card">
        <strong>Difficulty_Staying_Seated</strong> 💺: Trouble sitting quietly.
        </div>
        <div class="feature-card">
        <strong>Excessive_Talking</strong> 🗣️: Talks more than expected.
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="feature-card">
        <strong>Impulsive_Behavior</strong> ⚡: Acts without thinking.
        </div>
        <div class="feature-card">
        <strong>Interrupts_Others</strong> 🗯️: Frequently cuts off others.
        </div>
        <div class="feature-card">
        <strong>Difficulty_Waiting_Turn</strong> ⏳: Struggles to wait.
        </div>
        """, unsafe_allow_html=True)

with tab3:
    st.subheader("Attention-Related Features", divider="orange")
    # Continue similar pattern for attention features

with tab4:
    st.subheader("Lifestyle & Other Factors", divider="orange")
    # Continue similar pattern for lifestyle factors

# Add some spacing
st.markdown("<br>", unsafe_allow_html=True)

# Success message with better styling
st.success("""
✅ These features together help the model predict ADHD tendencies and provide personalized activity suggestions.
""")

# Footer
st.markdown("---")
st.caption("© 2025 ADHD Support App | For educational purposes only | Consult healthcare professionals for formal diagnosis")