import streamlit as st
import base64

st.set_page_config(
    page_title="What is ADHD",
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
        /* Import modern font */
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');
        
        /* Apply font throughout */
        html, body, [class*="css"] {{
            font-family: 'Poppins', sans-serif;
        }}
        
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
            background-color: rgba(255, 255, 255, 0.85);
            padding: 2rem;
            border-radius: 15px;
            margin: 1rem;
            max-width: 95%;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
            backdrop-filter: blur(10px);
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
        
        /* Info card styling */
        .info-card {{
            background: linear-gradient(135deg, rgba(255, 165, 0, 0.15) 0%, rgba(255, 140, 0, 0.1) 100%);
            padding: 25px;
            border-radius: 15px;
            border-left: 5px solid #FF8C00;
            margin: 20px 0;
            height: 100%;
        }}
        
        .info-card h3 {{
            color: #0D1B2A;
            margin-top: 0;
            margin-bottom: 15px;
            font-size: 24px;
            font-weight: 600;
        }}
        
        .info-card p {{
            color: #0D1B2A;
            font-size: 17px;
            line-height: 1.6;
            margin-bottom: 15px;
        }}
        
        .info-card ul {{
            color: #0D1B2A;
            font-size: 17px;
            line-height: 1.6;
            padding-left: 20px;
        }}
        
        .info-card li {{
            margin-bottom: 8px;
        }}
        
        /* Header styling - CHANGED TO LEFT ALIGN */
        .page-header {{
            text-align: left;  /* Changed from center to left */
            margin-bottom: 30px;
            padding-left: 10px;
        }}
        
        .page-header h1 {{
            color: #0D1B2A;
            font-size: 2.8rem;
            margin-bottom: 15px;
            font-weight: 700;
        }}
        
        .page-header p {{
            color: #0D1B2A;
            font-size: 18px;
            max-width: 100%;  /* Changed from 800px to 100% */
            margin: 0;  /* Removed auto margin */
        }}
        
        /* Importance section */
        .importance-section {{
            background: linear-gradient(135deg, rgba(255, 140, 0, 0.2) 0%, rgba(255, 165, 0, 0.1) 100%);
            padding: 30px;
            border-radius: 15px;
            border-left: 5px solid #FF8C00;
            margin-top: 30px;
        }}
        
        .importance-section h3 {{
            color: #0D1B2A;
            font-size: 24px;
            margin-top: 0;
            margin-bottom: 20px;
        }}
        
        .importance-section p {{
            color: #0D1B2A;
            font-size: 18px;
            line-height: 1.6;
        }}
        
        /* Stat highlight */
        .stat-highlight {{
            background-color: rgba(255, 140, 0, 0.2);
            padding: 5px 12px;
            border-radius: 20px;
            font-weight: 600;
            display: inline-block;
            margin: 5px 0;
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
        /* Fallback styles would go here */
        </style>
        """,
        unsafe_allow_html=True
    )

# App content
st.markdown("""
<div class="page-header">
<h1>📖 Understanding ADHD</h1>
<p>ADHD (Attention-Deficit/Hyperactivity Disorder) is a common neurodevelopmental disorder that affects children and often continues into adulthood.</p>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="info-card">
    <h3>🧠 What is ADHD?</h3>
    <p>Children with ADHD may have trouble paying attention, controlling impulsive behaviors, or may be overly active. It's not just about being "energetic" - it's a real medical condition that affects brain development and functioning.</p>
    
    <p><strong>Common Symptoms:</strong></p>
    <ul>
    <li><span class="stat-highlight">Difficulty paying attention</span> or staying focused on tasks</li>
    <li><span class="stat-highlight">Trouble organizing tasks</span> and following instructions</li>
    <li><span class="stat-highlight">Forgetfulness</span> and frequent mistakes in schoolwork</li>
    <li><span class="stat-highlight">Impulsivity</span> (acting without thinking about consequences)</li>
    <li><span class="stat-highlight">Excessive talking</span> or constant restlessness</li>
    <li><span class="stat-highlight">Difficulty waiting turns</span> or interrupting others</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card">
    <h3>🔍 How is ADHD Detected?</h3>
    <p>ADHD is usually identified through a comprehensive evaluation process that considers multiple factors and perspectives:</p>
    
    <ul>
    <li><span class="stat-highlight">Behavioral observations</span> at home, school, and social settings</li>
    <li><span class="stat-highlight">Standardized questionnaires</span> completed by parents, teachers, and sometimes the child</li>
    <li><span class="stat-highlight">Clinical interviews</span> and psychological assessments</li>
    <li><span class="stat-highlight">Review of developmental</span>, medical, and family history</li>
    <li><span class="stat-highlight">Rule out other conditions</span> that might mimic ADHD symptoms</li>
    <li><span class="stat-highlight">Assessment of functional impairment</span> in daily activities</li>
    </ul>
    
    <p>There's no single test for ADHD - diagnosis requires evidence that symptoms significantly impair functioning in multiple settings.</p>
    </div>
    """, unsafe_allow_html=True)

# Importance section
st.markdown("""
<div class="importance-section">
<h3>🎗️ Why Early Detection Matters</h3>
<p>Identifying ADHD early is crucial because it allows parents, teachers, and specialists to provide the right support and interventions at a critical developmental stage. With proper strategies and understanding, children with ADHD can:</p>

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 15px; margin-top: 20px;">
<div>
<p>✅ <strong>Improve focus</strong> and academic performance</p>
<p>✅ <strong>Manage impulsivity</strong> and emotional regulation</p>
<p>✅ <strong>Develop social skills</strong> and build relationships</p>
</div>
<div>
<p>✅ <strong>Build self-esteem</strong> and confidence</p>
<p>✅ <strong>Succeed academically</strong> and personally</p>
<p>✅ <strong>Reduce family stress</strong> and improve home life</p>
</div>
</div>

<p style="margin-top: 20px; font-style: italic;">Early intervention can make a profound difference in a child's trajectory, helping them develop coping strategies that will serve them throughout their life.</p>
</div>
""", unsafe_allow_html=True)

# Add some quick facts
st.markdown("---")
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("""
    <div style="text-align: center; padding: 15px; background-color: rgba(255, 140, 0, 0.1); border-radius: 10px;">
    <h3 style="color: #0D1B2A; margin: 0;">~6.1 million</h3>
    <p style="color: #0D1B2A; margin: 5px 0 0 0;">Children diagnosed with ADHD in the US</p>
    </div>
    """, unsafe_allow_html=True)
    
with col2:
    st.markdown("""
    <div style="text-align: center; padding: 15px; background-color: rgba(255, 140, 0, 0.1); border-radius: 10px;">
    <h3 style="color: #0D1B2A; margin: 0;">~65%</h3>
    <p style="color: #0D1B2A; margin: 5px 0 0 0;">Of children with ADHD have co-occurring conditions</p>
    </div>
    """, unsafe_allow_html=True)
    
with col3:
    st.markdown("""
    <div style="text-align: center; padding: 15px; background-color: rgba(255, 140, 0, 0.1); border-radius: 10px;">
    <h3 style="color: #0D1B2A; margin: 0;">2-3x</h3>
    <p style="color: #0D1B2A; margin: 5px 0 0 0;">More common in boys than girls</p>
    </div>
    """, unsafe_allow_html=True)

# Footer note
st.markdown("""
<div style="text-align: center; margin-top: 30px; color: #0D1B2A; font-size: 14px;">
<p>💡 <em>This information is for educational purposes only. Always consult healthcare professionals for diagnosis and treatment.</em></p>
</div>
""", unsafe_allow_html=True)

# Footer
st.markdown("---")
st.caption("© 2025 ADHD Support App | For educational purposes only | Consult healthcare professionals for formal diagnosis")