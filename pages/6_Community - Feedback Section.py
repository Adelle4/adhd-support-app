import streamlit as st
import pandas as pd
import datetime

st.set_page_config(
    page_title="Community Feedback - ADHD Support",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Apply consistent styling with your other pages
st.markdown(
    """
    <style>
    /* Import modern font */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');
    
    /* Apply font throughout */
    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Content container styling */
    .main .block-container {
        background-color: rgba(255, 255, 255, 0.9);
        padding: 2rem;
        border-radius: 15px;
        margin: 1rem;
        max-width: 95%;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
    }
    
    /* Section headers */
    .section-header {
        background: linear-gradient(135deg, rgba(255, 165, 0, 0.2) 0%, rgba(255, 140, 0, 0.1) 100%);
        padding: 15px 20px;
        border-radius: 10px;
        border-left: 4px solid #FF8C00;
        margin: 25px 0 15px 0;
    }
    
    /* Feedback cards */
    .feedback-card {
        background: linear-gradient(135deg, rgba(255, 165, 0, 0.15) 0%, rgba(255, 140, 0, 0.1) 100%);
        padding: 20px;
        border-radius: 12px;
        border-left: 4px solid #FF8C00;
        margin: 15px 0;
    }
    
    .feedback-card h4 {
        color: #0D1B2A;
        margin-top: 0;
        margin-bottom: 10px;
    }
    
    .feedback-card p {
        color: #0D1B2A;
        margin: 5px 0;
        line-height: 1.5;
    }
    
    /* Role badges */
    .role-badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
        margin-right: 10px;
    }
    
    .role-teacher {
        background-color: rgba(76, 175, 80, 0.2);
        color: #2E7D32;
    }
    
    .role-parent {
        background-color: rgba(33, 150, 243, 0.2);
        color: #1565C0;
    }
    
    .role-specialist {
        background-color: rgba(156, 39, 176, 0.2);
        color: #7B1FA2;
    }
    
    /* Form styling */
    .stTextInput > div > div > input, 
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div > select {
        border: 2px solid #FF8C00;
        border-radius: 8px;
        padding: 10px;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #FF8C00 0%, #E67E00 100%);
        color: white;
        border: none;
        padding: 12px 24px;
        font-size: 16px;
        font-weight: 600;
        border-radius: 8px;
        transition: all 0.3s ease;
        width: 100%;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(230, 126, 0, 0.3);
    }
    
    /* Filter styling */
    .stSelectbox > div {
        margin-bottom: 20px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown("""
<div style="text-align: left;">
<h1 style="color: #0D1B2A; margin-bottom: 10px;">🗣️ Community Feedback & Reviews</h1>
<p style="color: #0D1B2A; font-size: 18px;">Share your experiences, strategies, and resources with our supportive community</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="feedback-card">
<p><strong>Welcome to our Community Space!</strong> Here, teachers, specialists, and parents can:</p>
<ul>
<li>📝 Share successful ADHD strategies and activities</li>
<li>💬 Exchange experiences and support each other</li>
<li>📚 Recommend helpful resources and references</li>
<li>🌟 Provide feedback about what works best</li>
</ul>
</div>
""", unsafe_allow_html=True)

# =======================
# Input Section
# =======================
st.markdown('<div class="section-header"><h3>✏️ Share Your Experience</h3></div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    name = st.text_input("Your Name", placeholder="Enter your name")
    role = st.selectbox("Your Role", ["Teacher", "Parent", "Specialist", "Educator", "Therapist"])

with col2:
    date = st.date_input("Date", datetime.date.today())
    reference = st.text_input("Reference (optional)", placeholder="Website, book, or study reference")

comment = st.text_area("Your Comment / Review / Strategy", 
                      placeholder="Share your experience, successful strategies, activity ideas, or feedback...",
                      height=150)

# =======================
# Save feedback
# =======================
if st.button("📤 Submit Your Contribution"):
    if not name or not comment:
        st.warning("Please provide at least your name and comment.")
    else:
        new_entry = {
            "Name": name,
            "Role": role,
            "Date": date.strftime("%Y-%m-%d"),
            "Comment": comment,
            "Reference": reference if reference else "None provided"
        }

        # Load existing feedback or create new DataFrame
        try:
            feedback_df = pd.read_csv("community_feedback.csv")
        except FileNotFoundError:
            feedback_df = pd.DataFrame(columns=["Name", "Role", "Date", "Comment", "Reference"])

        feedback_df = pd.concat([feedback_df, pd.DataFrame([new_entry])], ignore_index=True)
        feedback_df.to_csv("community_feedback.csv", index=False)
        st.success("✅ Thank you for your contribution! Your insights help our community grow.")
        st.balloons()

# =======================
# Display all feedback
# =======================
st.markdown('<div class="section-header"><h3>💬 Community Contributions</h3></div>', unsafe_allow_html=True)

try:
    feedback_df = pd.read_csv("community_feedback.csv")
    
    # Optional: Filter by Role
    st.markdown("**🔍 Filter by Role**")
    filter_role = st.selectbox("", ["All Roles", "Teacher", "Parent", "Specialist", "Educator", "Therapist"], label_visibility="collapsed")
    
    if filter_role != "All Roles":
        filtered_df = feedback_df[feedback_df["Role"] == filter_role]
    else:
        filtered_df = feedback_df
    
    if len(filtered_df) == 0:
        st.info("No feedback yet for this role. Be the first to contribute!")
    else:
        # Display as beautiful cards instead of dataframe
        for _, row in filtered_df.iterrows():
            role_class = f"role-{row['Role'].lower()}"
            if row['Role'] == "Specialist":
                role_class = "role-specialist"
            elif row['Role'] == "Parent":
                role_class = "role-parent"
            else:
                role_class = "role-teacher"
            
            st.markdown(f"""
            <div class="feedback-card">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;">
                <h4>{row['Name']}</h4>
                <span class="role-badge {role_class}">{row['Role']}</span>
            </div>
            <p style="color: #666; font-size: 14px; margin-bottom: 15px;">{row['Date']}</p>
            <p>{row['Comment']}</p>
            """, unsafe_allow_html=True)
            
            if row['Reference'] and row['Reference'] != "None provided":
                st.markdown(f"""
                <p style="color: #888; font-size: 14px; margin-top: 10px;">
                <strong>Reference:</strong> {row['Reference']}
                </p>
                """, unsafe_allow_html=True)
            
            st.markdown("</div>", unsafe_allow_html=True)

except FileNotFoundError:
    st.markdown("""
    <div class="feedback-card">
    <h4>👋 Be the First to Contribute!</h4>
    <p>No one has shared their experiences yet. Your insights could help other parents, teachers, and specialists!</p>
    <p>Share what ADHD strategies have worked for you, activities that engage children, or resources you've found helpful.</p>
    </div>
    """, unsafe_allow_html=True)

# Community guidelines
st.markdown("---")
st.markdown("""
<div style="background: linear-gradient(135deg, rgba(255, 165, 0, 0.1) 0%, rgba(255, 140, 0, 0.05) 100%); 
            padding: 20px; border-radius: 10px;">
<h4 style="color: #0D1B2A; margin-top: 0;">📋 Community Guidelines</h4>
<ul style="color: #0D1B2A;">
<li>💙 Be respectful and supportive of all community members</li>
<li>🔒 Respect privacy - avoid sharing personal information</li>
<li>📚 Provide references when sharing research or specific resources</li>
<li>🌟 Focus on sharing positive, helpful strategies and experiences</li>
<li>🤝 Remember that every child is unique - what works for one may not work for all</li>
</ul>
</div>
""", unsafe_allow_html=True)

# Footer
st.markdown("---")
st.caption("© 2025 ADHD Support App | For educational purposes only | Consult healthcare professionals for formal diagnosis")