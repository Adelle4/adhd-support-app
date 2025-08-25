import streamlit as st
import base64

st.set_page_config(
    page_title="Explore Resources - ADHD Support",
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
            background-color: rgba(255, 255, 255, 0.9);
            padding: 2rem;
            border-radius: 15px;
            margin: 1rem;
            max-width: 95%;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
            backdrop-filter: blur(10px);
        }}
        
        /* Style the sidebar */
        section[data-testid="stSidebar"] {{
            background-color: rgba(255, 140, 0, 0.15) !important;
            backdrop-filter: blur(10px);
        }}
        
        /* Resource card styling */
        .resource-card {{
            background: linear-gradient(135deg, rgba(255, 165, 0, 0.15) 0%, rgba(255, 140, 0, 0.1) 100%);
            padding: 20px;
            border-radius: 12px;
            border-left: 5px solid #FF8C00;
            margin: 15px 0;
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }}
        
        .resource-card:hover {{
            transform: translateY(-3px);
            box-shadow: 0 6px 16px rgba(255, 140, 0, 0.2);
        }}
        
        .resource-card h4 {{
            color: #0D1B2A;
            margin-top: 0;
            margin-bottom: 10px;
            font-weight: 600;
        }}
        
        .resource-card p {{
            color: #0D1B2A;
            margin: 0;
            font-size: 15px;
        }}
        
        /* Button styling */
        .resource-button {{
            background: linear-gradient(135deg, #FF8C00 0%, #E67E00 100%);
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 8px;
            font-weight: 500;
            text-decoration: none;
            display: inline-block;
            margin-top: 10px;
            transition: all 0.3s ease;
        }}
        
        .resource-button:hover {{
            transform: translateY(-2px);
            box-shadow: 0 4px 8px rgba(230, 126, 0, 0.3);
            color: white;
            text-decoration: none;
        }}
        
        /* Age group buttons */
        .stRadio > div {{
            flex-direction: row;
            gap: 10px;
        }}
        
        .stRadio [role="radiogroup"] {{
            flex-direction: row;
            gap: 15px;
        }}
        
        .stRadio [data-testid="stRadio"] label {{
            background-color: rgba(255, 165, 0, 0.1);
            padding: 10px 20px;
            border-radius: 8px;
            border: 2px solid transparent;
            transition: all 0.3s ease;
        }}
        
        .stRadio [data-testid="stRadio"] label:hover {{
            background-color: rgba(255, 165, 0, 0.2);
        }}
        
        .stRadio [data-testid="stRadio"] [aria-checked="true"] label {{
            background-color: #FF8C00;
            color: white;
            border-color: #E67E00;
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
        
        /* Category styling */
        .category-section {{
            margin: 30px 0;
        }}
        
        .category-header {{
            background: linear-gradient(135deg, rgba(255, 140, 0, 0.2) 0%, rgba(255, 165, 0, 0.1) 100%);
            padding: 15px 20px;
            border-radius: 10px;
            margin-bottom: 20px;
            border-left: 4px solid #FF8C00;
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
<h1>🎯 ADHD Resources & Activities</h1>
<p>Discover age-appropriate resources, tools, and activities to support children with ADHD</p>
</div>
""", unsafe_allow_html=True)

# Age group selection with better styling
st.markdown("### 👶 Select Age Group")
age_group = st.radio(
    "",
    ["3–6 Years", "7–10 Years", "11+ Years"],
    horizontal=True,
    label_visibility="collapsed"
)

# Resource data with categories and descriptions
resources = {
    "3–6 Years": {
        "Digital Games & Apps": [
            {"name": "WonderTree – Engaging Games for ADHD", "url": "https://www.wondertree.co/treatment-for-childhood-adhd", "desc": "Interactive games designed to improve focus and cognitive skills in young children"},
            {"name": "Lingokids – Interactive Activities", "url": "https://lingokids.com/blog/posts/6-engaging-activities-for-kids-with-adhd", "desc": "Fun educational activities that promote attention and learning"}
        ],
        "Focus & Attention Activities": [
            {"name": "Therapist Aid – Focus Fish", "url": "https://www.therapistaid.com/activity/focus-fish", "desc": "Creative activity to help children practice and improve concentration"},
            {"name": "Simple Memory Matching Games", "url": "https://example.com/memory-games", "desc": "Classic card games that enhance memory and attention span"}
        ],
        "Calming & Regulation": [
            {"name": "Gympanzees – Calming Activities", "url": "https://www.gympanzees.org/services/online-resource-hub/adhd", "desc": "10 calming and regulating activities specifically designed for ADHD"}
        ]
    },
    "7–10 Years": {
        "Educational Games": [
            {"name": "MentalUP – ADHD Games for Kids", "url": "https://www.mentalup.co/blog/attention-games-for-adhd", "desc": "Scientifically designed games to improve attention and cognitive skills"},
            {"name": "ADDitude – Educational Video Games", "url": "https://www.additudemag.com/educational-video-games-for-adhd-kids-focus/", "desc": "Curated list of video games that can help with focus and learning"}
        ],
        "Learning Strategies": [
            {"name": "Forbrain – ADHD Learning Activities", "url": "https://www.forbrain.com/adhd-learning/adhd-activities-for-kids/", "desc": "Practical activities to support learning and concentration"},
            {"name": "Organization Tools for Kids", "url": "https://example.com/organization-tools", "desc": "Tools and techniques to help with task organization and planning"}
        ]
    },
    "11+ Years": {
        "Digital Therapeutics": [
            {"name": "EndeavorRx – FDA-Approved Video Game", "url": "https://www.endeavorrx.com/about-endeavorrx/", "desc": "First FDA-approved video game treatment for improving attention in children with ADHD"},
            {"name": "Focus-Boosting Apps", "url": "https://example.com/focus-apps", "desc": "Mobile applications designed to improve concentration and time management"}
        ],
        "Study & Life Skills": [
            {"name": "Executive Functioning Strategies", "url": "https://example.com/executive-functioning", "desc": "Techniques to improve planning, organization, and task completion"},
            {"name": "Time Management Tools", "url": "https://example.com/time-management", "desc": "Resources to help teens manage their time and responsibilities effectively"}
        ]
    }
}

# Display resources by category
st.markdown(f'<div class="category-header"><h3>📚 Recommended Resources for {age_group}</h3></div>', unsafe_allow_html=True)

for category, items in resources[age_group].items():
    st.subheader(f"🏷️ {category}")
    
    for resource in items:
        st.markdown(f"""
        <div class="resource-card">
            <h4>{resource['name']}</h4>
            <p>{resource['desc']}</p>
            <a href="{resource['url']}" target="_blank" class="resource-button">Visit Resource</a>
        </div>
        """, unsafe_allow_html=True)

# Additional helpful sections
st.markdown("---")
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="category-header"><h3>💡 Tips for Using These Resources</h3></div>
    <div class="resource-card">
        <h4>Start Small</h4>
        <p>Begin with short sessions (5-10 minutes) and gradually increase duration</p>
    </div>
    <div class="resource-card">
        <h4>Be Consistent</h4>
        <p>Regular practice is more effective than occasional long sessions</p>
    </div>
    <div class="resource-card">
        <h4>Make it Fun</h4>
        <p>Keep activities enjoyable to maintain engagement and motivation</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="category-header"><h3>📋 Activity Planning</h3></div>
    <div class="resource-card">
        <h4>Daily Schedule Template</h4>
        <p>Download our printable schedule to help structure activities</p>
        <button class="resource-button">Download PDF</button>
    </div>
    <div class="resource-card">
        <h4>Progress Tracker</h4>
        <p>Track improvements and celebrate small victories</p>
        <button class="resource-button">Download Tracker</button>
    </div>
    """, unsafe_allow_html=True)

# Footer note
st.markdown("""
<div style="text-align: center; margin-top: 40px; padding: 20px; background-color: rgba(255, 165, 0, 0.1); border-radius: 10px;">
<p style="color: #0D1B2A; margin: 0;"><strong>💡 Remember:</strong> These resources are supplements to professional guidance. Always consult with healthcare providers for personalized recommendations.</p>
</div>
""", unsafe_allow_html=True)

# Footer
st.markdown("---")
st.caption("© 2025 ADHD Support App | For educational purposes only | Consult healthcare professionals for formal diagnosis")