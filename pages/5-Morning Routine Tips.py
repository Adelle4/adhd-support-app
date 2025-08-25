import streamlit as st
import base64

st.set_page_config(
    page_title="ADHD Morning Routine Tips",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load and encode the image
try:
    with open("image_idea3.jpg", "rb") as f:
        image_bytes = f.read()
    
    encoded_image = base64.b64encode(image_bytes).decode()
    
    # Enhanced styling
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

        /* Remove Streamlit top white header */
        header[data-testid="stHeader"] {{
            background: transparent !important;
            height: 0rem;
        }}
        header .stToolbar {{
            display: none !important;
        }}

        /* Content container styling */
        .main .block-container {{
            background-color: rgba(255, 255, 255, 0.9);
            padding: 2rem;
            border-radius: 15px;
            margin: 1rem auto;
            max-width: 95%;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        }}
        
        /* Section headers */
        .section-header {{
            background: linear-gradient(135deg, rgba(255, 165, 0, 0.2) 0%, rgba(255, 140, 0, 0.1) 100%);
            padding: 15px 20px;
            border-radius: 10px;
            border-left: 4px solid #FF8C00;
            margin: 25px 0 15px 0;
        }}
        
        /* Tip cards */
        .tip-card {{
            background: linear-gradient(135deg, rgba(255, 165, 0, 0.15) 0%, rgba(255, 140, 0, 0.1) 100%);
            padding: 20px;
            border-radius: 12px;
            border-left: 4px solid #FF8C00;
            margin: 15px 0;
        }}
        
        .tip-card h4 {{
            color: #0D1B2A;
            margin-top: 0;
            margin-bottom: 10px;
        }}
        
        .tip-card ul {{
            color: #0D1B2A;
            margin: 0;
            padding-left: 20px;
        }}
        
        .tip-card li {{
            margin-bottom: 8px;
            line-height: 1.5;
        }}
        
        /* Checklist styling */
        .checklist-container {{
            background: linear-gradient(135deg, rgba(255, 165, 0, 0.1) 0%, rgba(255, 140, 0, 0.05) 100%);
            padding: 25px;
            border-radius: 15px;
            border: 2px dashed #FF8C00;
            margin: 20px 0;
        }}
        
        /* Resource links */
        .resource-link {{
            background: linear-gradient(135deg, rgba(255, 165, 0, 0.1) 0%, rgba(255, 140, 0, 0.05) 100%);
            padding: 15px;
            border-radius: 8px;
            margin: 10px 0;
            transition: all 0.3s ease;
        }}
        
        .resource-link:hover {{
            background: linear-gradient(135deg, rgba(255, 165, 0, 0.2) 0%, rgba(255, 140, 0, 0.1) 100%);
        }}
        </style>

        <!-- Banner injected here -->
        <div class="banner"></div>
        """,
        unsafe_allow_html=True
    )
    
except FileNotFoundError:
    st.error("Background image not found. Banner not loaded.")

# ========================
# Enhanced ADHD Morning Routine Tips
# ========================

st.markdown("""
<div style="text-align: left;">
<h1 style="color: #0D1B2A; margin-bottom: 10px;">🌅 ADHD Morning Routine Guide</h1>
<p style="color: #0D1B2A; font-size: 18px;">Structured morning routines help children with ADHD start their day focused, calm, and ready to learn</p>
</div>
""", unsafe_allow_html=True)

# Create tabs for different sections
tab1, tab2, tab3, tab4 = st.tabs(["📋 Routine Strategies", "✅ Interactive Checklist", "🍎 Nutrition Tips", "📚 Resources"])

with tab1:
    st.markdown('<div class="section-header"><h3>🧩 Morning Preparation Strategies</h3></div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="tip-card">
        <h4>⏰ Time Management</h4>
        <ul>
        <li><strong>Consistent wake-up time</strong> – helps regulate the body's internal clock</li>
        <li><strong>Visual timers</strong> – countdown for each task to maintain focus</li>
        <li><strong>Buffer time</strong> – add extra 15 minutes to avoid rushing</li>
        <li><strong>Predictable sequence</strong> – same order of tasks every day</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="tip-card">
        <h4>🛏️ Bedroom Routine</h4>
        <ul>
        <li><strong>Make bed immediately</strong> – small accomplishment builds momentum</li>
        <li><strong>Clothes prepared overnight</strong> – eliminates morning decisions</li>
        <li><strong>Natural light exposure</strong> – open curtains to help wake up naturally</li>
        <li><strong>Quiet space</strong> – minimize distractions during morning routine</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="tip-card">
        <h4>🎯 Focus & Attention</h4>
        <ul>
        <li><strong>Step-by-step checklist</strong> – visual guide posted in visible area</li>
        <li><strong>One task at a time</strong> – complete before moving to next activity</li>
        <li><strong>Minimize distractions</strong> – reduce noise and visual clutter</li>
        <li><strong>Positive reinforcement</strong> – praise completed tasks immediately</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="tip-card">
        <h4>😊 Emotional Regulation</h4>
        <ul>
        <li><strong>Calming activities</strong> – 5 minutes of stretching or deep breathing</li>
        <li><strong>Mood music</strong> – play favorite songs to boost motivation</li>
        <li><strong>Predictable transitions</strong> – warnings before changing activities</li>
        <li><strong>Choice opportunities</strong> – limited options to maintain control</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

with tab2:
    st.markdown('<div class="section-header"><h3>✅ Interactive Morning Checklist</h3></div>', unsafe_allow_html=True)
    st.markdown("Check off steps as you complete them. Perfect for building consistency and independence!")
    
    st.markdown('<div class="checklist-container">', unsafe_allow_html=True)
    
    morning_steps = [
        "🌅 Wake up at scheduled time",
        "💧 Drink a glass of water",
        "🛏️ Make the bed",
        "🚿 Shower or wash face",
        "👕 Get dressed (clothes prepared overnight)",
        "🦷 Brush teeth",
        "📦 Check backpack is ready",
        "🍎 Eat healthy breakfast",
        "💊 Take any morning medications",
        "🎒 Gather lunch and supplies",
        "👋 Positive goodbye to family"
    ]
    
    # Initialize session state for checklist if not exists
    if 'checklist_items' not in st.session_state:
        st.session_state.checklist_items = {step: False for step in morning_steps}
    
    # Display checkboxes
    for step in morning_steps:
        st.session_state.checklist_items[step] = st.checkbox(
            step, 
            value=st.session_state.checklist_items[step],
            key=step
        )
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Progress tracking
    completed = sum(st.session_state.checklist_items.values())
    total = len(morning_steps)
    progress = completed / total if total > 0 else 0
    
    st.progress(progress)
    st.caption(f"**Progress: {completed}/{total} tasks completed** ({int(progress*100)}%)")
    
    if completed == total:
        st.balloons()
        st.success("🎉 Amazing! Perfect morning routine completed!")

with tab3:
    st.markdown('<div class="section-header"><h3>🍎 Nutrition & Energy Management</h3></div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="tip-card">
        <h4>🥣 Breakfast Essentials</h4>
        <ul>
        <li><strong>Protein-rich foods</strong> – eggs, Greek yogurt, nut butter</li>
        <li><strong>Complex carbohydrates</strong> – whole grain toast, oatmeal</li>
        <li><strong>Healthy fats</strong> – avocado, nuts, seeds</li>
        <li><strong>Limit sugar</strong> – avoid sugary cereals and pastries</li>
        <li><strong>Hydration</strong> – water first thing in the morning</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="tip-card">
        <h4>🚫 Avoid These</h4>
        <ul>
        <li><strong>Sugary cereals</strong> – cause energy spikes and crashes</li>
        <li><strong>Fruit juices</strong> – high in sugar, low in fiber</li>
        <li><strong>Processed foods</strong> – artificial colors and preservatives</li>
        <li><strong>Excessive caffeine</strong> – can increase anxiety</li>
        <li><strong>Skipping breakfast</strong> – leads to poor concentration</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="tip-card">
    <h4>🥪 School Snack Ideas</h4>
    <ul>
    <li><strong>Apple slices with almond butter</strong></li>
    <li><strong>Cheese sticks and whole grain crackers</strong></li>
    <li><strong>Vegetable sticks with hummus</strong></li>
    <li><strong>Greek yogurt with berries</strong></li>
    <li><strong>Trail mix with nuts and dried fruit</strong></li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

with tab4:
    st.markdown('<div class="section-header"><h3>📚 Additional Resources</h3></div>', unsafe_allow_html=True)
    
    resources = [
        {"name": "CDC ADHD Facts and Resources", "url": "https://www.cdc.gov/ncbddd/adhd/facts.html"},
        {"name": "Child Mind Institute ADHD Resources", "url": "https://childmind.org/topics/concerns/adhd/"},
        {"name": "Understood.org Morning Routine Tips", "url": "https://www.understood.org/articles/morning-routine-kids-adhd"},
        {"name": "ADDitude Magazine ADHD Strategies", "url": "https://www.additudemag.com/category/parenting-adhd-kids/"},
        {"name": "CHADD Organization Resources", "url": "https://chadd.org/for-parents/overview/"}
    ]
    
    for resource in resources:
        st.markdown(f"""
        <div class="resource-link">
        <a href="{resource['url']}" target="_blank" style="color: #0D1B2A; text-decoration: none; font-weight: 500;">
        🔗 {resource['name']}
        </a>
        </div>
        """, unsafe_allow_html=True)

# Motivational section
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 25px; background: linear-gradient(135deg, rgba(255, 165, 0, 0.1) 0%, rgba(255, 140, 0, 0.05) 100%); border-radius: 15px;">
<h3 style="color: #0D1B2A; margin-top: 0;">🌟 Remember</h3>
<p style="color: #0D1B2A; font-size: 17px; margin-bottom: 0;">
<strong>Consistency is key!</strong> It takes 3-4 weeks to establish a new routine. 
Celebrate small victories and be patient with the process. Every successful morning 
builds confidence and independence for your child.
</p>
</div>
""", unsafe_allow_html=True)

# Footer
st.markdown("---")
st.caption("© 2025 ADHD Support App | For educational purposes only | Consult healthcare professionals for formal diagnosis")