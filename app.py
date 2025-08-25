import streamlit as st
import base64

st.set_page_config(
    page_title="ADHD Support App",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load and encode the background image
try:
    with open("image_idea4.jpg", "rb") as f:
        image_bytes = f.read()
    
    encoded_image = base64.b64encode(image_bytes).decode()
    
    # Set page background with original image
    st.markdown(
        f"""
        <style>
        /* Import Google Font */
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@600;700&display=swap');
        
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
            background-color: rgba(255, 255, 255, 0.8);
            padding: 2rem;
            border-radius: 15px;
            margin: 1rem;
            max-width: 90%;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
            backdrop-filter: blur(10px);
        }}
        
        /* Style the sidebar */
        section[data-testid="stSidebar"] {{
            background-color: rgba(255, 140, 0, 0.15) !important;
            backdrop-filter: blur(10px);
        }}
        
        /* Sidebar text */
        .stSidebar .stMarkdown {{
            color: #0D1B2A;
            font-weight: bold;
        }}
        
        .stSidebar h1, .stSidebar h2, .stSidebar h3 {{
            color: #0D1B2A !important;
        }}
        
        /* Title styling - UPDATED FONT */
        .main-title {{
            font-family: 'Poppins', sans-serif !important;
            color: #0D1B2A;
            font-size: 2.8rem !important;
            text-align: left;
            margin-bottom: 1.5rem !important;
            text-shadow: 2px 2px 4px rgba(255, 255, 255, 0.7);
            padding-left: 10px;
        }}
        
        /* Orange transparent box styling */
        .feature-card {{
            padding: 25px;
            background-color: rgba(255, 165, 0, 0.25);
            color: #0D1B2A;
            border-radius: 15px;
            text-align: center;
            border: 2px solid #FF8C00;
            margin: 15px 0;
            transition: transform 0.3s ease;
        }}
        
        .feature-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 10px 20px rgba(0, 0, 0, 0.15);
        }}
        
        .feature-card h3 {{
            color: #0D1B2A;
            margin-bottom: 15px;
            font-size: 24px;
        }}
        
        .feature-card p {{
            color: #0D1B2A;
            font-size: 18px;
            margin: 0;
        }}
        
        /* Custom bullet points */
        .custom-list {{
            list-style-type: none;
            padding-left: 0;
        }}
        
        .custom-list li {{
            margin-bottom: 12px;
            padding-left: 30px;
            position: relative;
            font-size: 18px;
        }}
        
        .custom-list li:before {{
            content: "✓";
            color: #FF8C00;
            font-weight: bold;
            position: absolute;
            left: 0;
            font-size: 22px;
        }}
        
        /* Button styling */
        .stButton > button {{
            background-color: #FF8C00;
            color: white;
            border: none;
            padding: 12px 24px;
            text-align: center;
            text-decoration: none;
            display: inline-block;
            font-size: 18px;
            margin: 10px 2px;
            cursor: pointer;
            border-radius: 25px;
            transition: all 0.3s ease;
            font-weight: bold;
            width: 100%;
        }}
        
        .stButton > button:hover {{
            background-color: #E67E00;
            transform: scale(1.05);
            box-shadow: 0 4px 8px rgba(0,0,0,0.2);
        }}
        
        /* Divider styling */
        .divider {{
            height: 3px;
            background: linear-gradient(90deg, transparent, #FF8C00, transparent);
            margin: 30px 0;
            border: none;
        }}
        
        /* Call to action section - UPDATED TO LEFT ALIGN */
        .cta-section {{
            background: linear-gradient(135deg, rgba(255, 165, 0, 0.1) 0%, rgba(255, 140, 0, 0.05) 100%);
            padding: 25px;
            border-radius: 15px;
            border-left: 4px solid #FF8C00;
            margin: 25px 0;
            text-align: left; /* Changed from center to left */
        }}
        </style>
        """,
        unsafe_allow_html=True
    )
    
except FileNotFoundError:
    st.error("Background image not found. Using default background.")
    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@600;700&display=swap');
        
        .stApp {{
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        }}

        header[data-testid="stHeader"] {{
            background: transparent !important;
            height: 0rem;
        }}
        header .stToolbar {{
            display: none !important;
        }}
        
        section[data-testid="stSidebar"] {{
            background-color: rgba(255, 255, 255, 0.1) !important;
            backdrop-filter: blur(5px);
        }}
        
        .stSidebar .stMarkdown {{
            color: #0D1B2A;
            font-weight: bold;
        }}
        
        .stSidebar h1, .stSidebar h2, .stSidebar h3 {{
            color: #0D1B2A !important;
        }}
        
        /* Title styling - UPDATED FONT */
        .main-title {{
            font-family: 'Poppins', sans-serif !important;
            color: #0D1B2A;
            font-size: 2.8rem !important;
            text-align: left;
            margin-bottom: 1.5rem !important;
            padding-left: 10px;
        }}
        
        .feature-card {{
            padding: 25px;
            background-color: rgba(0, 0, 0, 0.3);
            color: #FF8C00;
            border-radius: 15px;
            text-align: center;
            border: 2px solid #FF8C00;
            margin: 15px 0;
        }}
        
        .feature-card h3 {{
            color: #FF8C00;
            margin-bottom: 15px;
            font-size: 24px;
        }}
        
        .feature-card p {{
            color: #FF8C00;
            font-size: 18px;
            margin: 0;
        }}
        
        /* Call to action section - UPDATED TO LEFT ALIGN */
        .cta-section {{
            background: linear-gradient(135deg, rgba(255, 165, 0, 0.1) 0%, rgba(255, 140, 0, 0.05) 100%);
            padding: 25px;
            border-radius: 15px;
            border-left: 4px solid #FF8C00;
            margin: 25px 0;
            text-align: left; /* Changed from center to left */
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# App content
st.markdown('<h1 class="main-title">ADHD Assessment & Support Tool</h1>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        """
        <div class="feature-card">
            <h3>🔍 Early Detection</h3>
            <p>Identify potential ADHD patterns through behavioral analysis</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        """
        <div class="feature-card">
            <h3>🎯 Personalized Activities</h3>
            <p>Age-appropriate interventions tailored to each child's needs</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        """
        <div class="feature-card">
            <h3>📊 Progress Tracking</h3>
            <p>Monitor improvements and adjust strategies over time</p>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown('<hr class="divider">', unsafe_allow_html=True)

st.subheader("Welcome Educators, Specialists, and Parents!")
st.markdown("""
Our application is designed to help predict **ADHD tendencies in children** based on their daily habits, 
behaviors, and activities.<br>
We provide evidence-based insights and personalized recommendations to support 
each child's unique needs.
""", unsafe_allow_html=True)

# ======================= MOVED SECTION STARTS HERE =======================
# Call to action - MOVED to appear after description and before bullet points
st.markdown("""
<div class="cta-section">
<h3>Get Started Today</h3>
<p>Begin your journey to better understand and support children with ADHD</p>
</div>
""", unsafe_allow_html=True)

# Use navigation to other pages - aligned left
col_btn1, col_btn2 = st.columns(2)
with col_btn1:
    if st.button("Begin Assessment", help="Start the ADHD screening process", use_container_width=True):
        st.switch_page("pages/3_Begin_Assessment.py")
with col_btn2:
    if st.button("Explore Resources", help="View helpful materials and activities", use_container_width=True):
        st.switch_page("pages/4_Explore_Resources.py")
# ======================= MOVED SECTION ENDS HERE =======================

st.markdown("""
<ul class="custom-list">
<li>Comprehensive assessment tools based on established ADHD screening methods</li>
<li>Personalized activity suggestions tailored to the child's age and needs</li>
<li>Resources for educators and parents to better support children with ADHD tendencies</li>
<li>Progress monitoring to track improvements over time</li>
<li>Evidence-based strategies that can be implemented at home and in the classroom</li>
</ul>
""", unsafe_allow_html=True)

st.markdown("""
### Our Mission
To make it easier for educators and specialists to identify possible ADHD patterns early 
and provide supportive interventions that can make a real difference in children's lives.
""")

st.markdown('<hr class="divider">', unsafe_allow_html=True)

# Footer
st.markdown("---")
st.caption("© 2025 ADHD Support App | For educational purposes only | Consult healthcare professionals for formal diagnosis")