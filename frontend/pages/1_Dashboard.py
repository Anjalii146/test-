import streamlit as st
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from frontend.utils import load_css, api
import io

# Page config
st.set_page_config(
    page_title="Dashboard - MoneyMate",
    page_icon="📊",
    layout="wide"
)

# Load custom CSS
load_css()

# Header
st.title("📊 Aur Bhai, Aaj Ka Kya Hisaab Hai?")
st.markdown("---")

# Fetch dashboard stats
stats = api.get_dashboard_stats()

if stats:
    # Display stats in 2x2 grid with pastel colors
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"""
        <div class="card-blue">
            <h3 style="color: #1E40AF; margin: 0;">💰 Income</h3>
            <h1 style="color: #1E40AF; margin: 10px 0;">₹{stats['income']:,.0f}</h1>
            <p style="color: #6B7280; margin: 0;">This month</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class="card-green">
            <h3 style="color: #065F46; margin: 0;">💎 Savings</h3>
            <h1 style="color: #065F46; margin: 10px 0;">₹{stats['savings']:,.0f}</h1>
            <p style="color: #6B7280; margin: 0;">Keep it up!</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="card-yellow">
            <h3 style="color: #92400E; margin: 0;">💸 Expenses</h3>
            <h1 style="color: #92400E; margin: 10px 0;">₹{stats['expense']:,.0f}</h1>
            <p style="color: #6B7280; margin: 0;">This month</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class="card-purple">
            <h3 style="color: #5B21B6; margin: 0;">{stats['weather_emoji']} Financial Weather</h3>
            <h2 style="color: #5B21B6; margin: 10px 0;">{stats['financial_weather']}</h2>
        </div>
        """, unsafe_allow_html=True)
else:
    st.error("Could not load dashboard stats. Make sure the backend is running on port 8000.")

st.markdown("---")

# Voice Input Hero Section
st.markdown("""
<div class="voice-container">
    <h2 style="color: #6200EA; margin-bottom: 10px;">🎙️ Ask MoneyMate Anything</h2>
    <p style="color: #1F2937; font-size: 1.1rem;">Record your voice and get instant financial advice powered by AI!</p>
</div>
""", unsafe_allow_html=True)

# Audio input
audio_value = st.audio_input("🎙️ Click to record your question")

if audio_value:
    with st.spinner("🤔 Analyzing your question..."):
        # Convert audio to bytes
        audio_bytes = audio_value.read()
        audio_file = io.BytesIO(audio_bytes)
        audio_file.name = "recording.wav"
        
        # Send to backend
        result = api.analyze_voice(audio_file)
        
        if result:
            # Show transcription
            mode_emoji = "🤖" if result.get('mode') == 'live' else "💭"
            mode_text = "Live AI" if result.get('mode') == 'live' else "Mock Mode"
            
            st.markdown(f"""
            <div style="background: #F3F4F6; border-left: 4px solid #6200EA; padding: 15px; border-radius: 8px; margin: 15px 0;">
                <p style="color: #6B7280; margin: 0; font-size: 0.9rem;"><strong>You asked:</strong> "{result.get('transcription', 'N/A')}"</p>
                <p style="color: #6B7280; margin: 5px 0 0 0; font-size: 0.8rem;">{mode_emoji} {mode_text} • Model: {result.get('model', 'unknown')}</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Show AI response
            st.markdown(f"""
            <div class="ai-bubble">
                <strong>MoneyMate says:</strong><br><br>
                {result['ai_response']}
            </div>
            """, unsafe_allow_html=True)
            
            # Show tip if in mock mode
            if result.get('mode') == 'mock':
                st.info("💡 **Tip**: Replace `assets/service_account.json` with your actual Google Cloud credentials to enable live Gemini AI responses!")
        else:
            st.error("Could not analyze your voice. Please try again.")

# Tips Section
st.markdown("---")
st.subheader("💡 Quick Tips")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    **🎯 Track Daily**
    
    Check your dashboard every day to stay on top of your finances.
    """)

with col2:
    st.markdown("""
    **💰 Save First**
    
    Always save at least 20% of your income before spending.
    """)

with col3:
    st.markdown("""
    **📊 Review Monthly**
    
    Analyze your spending patterns every month to improve.
    """)
