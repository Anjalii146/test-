import streamlit as st
import requests
from typing import Dict, Any, Optional

# Backend API base URL
API_BASE_URL = "http://localhost:8001/api"

def load_css():
    """Inject GigShield-inspired CSS theme"""
    css = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
    
    /* Global Styles */
    .stApp {
        background-color: #F3F4F6;
        font-family: 'Inter', sans-serif;
    }
    
    /* All Text - Dark by Default */
    body, p, span, div, label, input, select, textarea {
        color: #1F2937 !important;
        font-family: 'Inter', sans-serif;
    }
    
    /* Headers */
    h1, h2, h3, h4, h5, h6 {
        color: #1F2937 !important;
        font-family: 'Inter', sans-serif;
        font-weight: 700;
    }
    
    h1 {
        color: #6200EA !important;
        font-size: 2.5rem;
        margin-bottom: 1rem;
    }
    
    /* Streamlit Specific Text */
    .stMarkdown, .stMarkdown p, .stMarkdown span {
        color: #1F2937 !important;
    }
    
    /* Captions and Small Text */
    .stCaption, small {
        color: #4B5563 !important;
    }
    
    /* Metric Cards */
    div[data-testid="stMetricValue"] {
        color: #6200EA !important;
        font-size: 2rem;
        font-weight: 700;
    }
    
    div[data-testid="stMetricLabel"] {
        color: #1F2937 !important;
        font-weight: 600;
    }
    
    div[data-testid="stMetricDelta"] {
        color: #4B5563 !important;
    }
    
    /* Cards with Glassmorphism */
    .css-1d391kg, .css-12oz5g7, div[data-testid="stVerticalBlock"] > div {
        background-color: white;
        border-radius: 15px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
        backdrop-filter: blur(10px);
    }
    
    /* Voice Container */
    .voice-container {
        border: 2px solid #6200EA;
        background: linear-gradient(135deg, #EDE9FE 0%, #F3E8FF 100%);
        border-radius: 15px;
        padding: 30px;
        text-align: center;
        margin: 20px 0;
        box-shadow: 0 8px 16px rgba(98, 0, 234, 0.1);
    }
    
    .voice-container h2, .voice-container p {
        color: #1F2937 !important;
    }
    
    /* AI Response Bubble */
    .ai-bubble {
        background: linear-gradient(135deg, #6200EA 0%, #7C3AED 100%);
        color: white !important;
        border-radius: 20px;
        padding: 20px 25px;
        margin: 20px 0;
        box-shadow: 0 4px 12px rgba(98, 0, 234, 0.3);
        font-size: 1.1rem;
        line-height: 1.6;
    }
    
    .ai-bubble, .ai-bubble * {
        color: white !important;
    }
    
    /* Pastel Cards */
    .card-blue {
        background: linear-gradient(135deg, #DBEAFE 0%, #BFDBFE 100%);
        border-radius: 15px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
    }
    
    .card-blue h1, .card-blue h2, .card-blue h3, .card-blue h4 {
        color: #1E40AF !important;
    }
    
    .card-blue p {
        color: #1F2937 !important;
    }
    
    .card-yellow {
        background: linear-gradient(135deg, #FEF3C7 0%, #FDE68A 100%);
        border-radius: 15px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
    }
    
    .card-yellow h1, .card-yellow h2, .card-yellow h3, .card-yellow h4 {
        color: #92400E !important;
    }
    
    .card-yellow p {
        color: #1F2937 !important;
    }
    
    .card-green {
        background: linear-gradient(135deg, #D1FAE5 0%, #A7F3D0 100%);
        border-radius: 15px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
    }
    
    .card-green h1, .card-green h2, .card-green h3, .card-green h4 {
        color: #065F46 !important;
    }
    
    .card-green p {
        color: #1F2937 !important;
    }
    
    .card-purple {
        background: linear-gradient(135deg, #EDE9FE 0%, #DDD6FE 100%);
        border-radius: 15px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
    }
    
    .card-purple h1, .card-purple h2, .card-purple h3, .card-purple h4 {
        color: #5B21B6 !important;
    }
    
    .card-purple p {
        color: #1F2937 !important;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #6200EA 0%, #7C3AED 100%);
        color: white !important;
        border: none;
        border-radius: 10px;
        padding: 12px 30px;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 12px rgba(98, 0, 234, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(98, 0, 234, 0.4);
    }
    
    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #1F2937;
    }
    
    section[data-testid="stSidebar"] h1, 
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] div {
        color: white !important;
    }
    
    /* Input Fields */
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input,
    .stSelectbox > div > div > select {
        border-radius: 10px;
        border: 2px solid #E5E7EB;
        padding: 10px;
        transition: all 0.3s ease;
        color: #1F2937 !important;
        background-color: white !important;
    }
    
    .stTextInput > div > div > input:focus,
    .stNumberInput > div > div > input:focus,
    .stSelectbox > div > div > select:focus {
        border-color: #6200EA;
        box-shadow: 0 0 0 3px rgba(98, 0, 234, 0.1);
    }
    
    /* Input Labels */
    .stTextInput label, .stNumberInput label, .stSelectbox label {
        color: #1F2937 !important;
        font-weight: 600;
    }
    
    /* Sliders */
    .stSlider > div > div > div {
        background-color: #6200EA;
    }
    
    .stSlider label {
        color: #1F2937 !important;
        font-weight: 600;
    }
    
    /* Info/Warning/Success Boxes */
    .stAlert {
        color: #1F2937 !important;
    }
    
    .stAlert p, .stAlert span, .stAlert div {
        color: #1F2937 !important;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        color: #1F2937 !important;
        font-weight: 600;
    }
    
    .streamlit-expanderContent {
        color: #1F2937 !important;
    }
    
    /* Links */
    a {
        color: #6200EA !important;
        text-decoration: none;
    }
    
    a:hover {
        text-decoration: underline;
    }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

class APIClient:
    """Wrapper for backend API calls"""
    
    @staticmethod
    def get_dashboard_stats() -> Optional[Dict[str, Any]]:
        """Fetch dashboard statistics"""
        try:
            response = requests.get(f"{API_BASE_URL}/dashboard-stats", timeout=5)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            st.error(f"Error fetching dashboard stats: {e}")
            return None
    
    @staticmethod
    def analyze_voice(audio_file) -> Optional[Dict[str, Any]]:
        """Send audio for analysis"""
        try:
            files = {"audio": audio_file}
            response = requests.post(f"{API_BASE_URL}/analyze-voice", files=files, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            st.error(f"Error analyzing voice: {e}")
            return None
    
    @staticmethod
    def optimize_debt(debt_amount: float, interest_rate: float, monthly_savings: float) -> Optional[Dict[str, Any]]:
        """Get debt optimization strategy"""
        try:
            payload = {
                "debt_amount": debt_amount,
                "interest_rate": interest_rate,
                "monthly_savings": monthly_savings
            }
            response = requests.post(f"{API_BASE_URL}/innovations/debt-optimize", json=payload, timeout=5)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            st.error(f"Error optimizing debt: {e}")
            return None
    
    @staticmethod
    def calculate_cross_border(amount_inr: float, target_currency: str) -> Optional[Dict[str, Any]]:
        """Calculate cross-border payment savings"""
        try:
            payload = {
                "amount_inr": amount_inr,
                "target_currency": target_currency
            }
            response = requests.post(f"{API_BASE_URL}/innovations/cross-border", json=payload, timeout=5)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            st.error(f"Error calculating cross-border: {e}")
            return None
    
    @staticmethod
    def predict_cashflow() -> Optional[Dict[str, Any]]:
        """Get cashflow prediction"""
        try:
            response = requests.post(f"{API_BASE_URL}/innovations/predict-cashflow", timeout=5)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            st.error(f"Error predicting cashflow: {e}")
            return None

# Create global API client instance
api = APIClient()
