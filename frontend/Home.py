import streamlit as st
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from frontend.utils import load_css

# Page config
st.set_page_config(
    page_title="MoneyMate - Your Gen Z Financial Buddy",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS
load_css()

# Sidebar
with st.sidebar:
    st.title("💰 MoneyMate")
    st.markdown("---")
    st.markdown("### Your Gen Z Financial Buddy")
    st.markdown("Navigate using the pages on the left!")
    st.markdown("---")
    st.markdown("**Features:**")
    st.markdown("📊 Dashboard")
    st.markdown("💳 Debt Optimizer")
    st.markdown("🌍 Forex Saver")
    st.markdown("📺 Subscription Hacker")
    st.markdown("🔮 Cash Flow Guardian")
    st.markdown("🤖 Agent Launchpad")

# Main content
st.title("Welcome to MoneyMate! 👋")

st.markdown("""
## Aur Bhai, Paisa Ka Hisaab Rakhna Hai? 💸

MoneyMate is your personal financial assistant designed specifically for Gen Z students in India.

### What Can I Do For You?

- **💬 Voice-Powered Insights**: Just speak your financial questions
- **📊 Smart Dashboard**: Track income, expenses, and savings at a glance
- **💳 Debt Strategy**: Optimize between paying debt and investing
- **🌍 Cross-Border Payments**: Save on forex fees
- **📺 Subscription Manager**: Detect and negotiate subscriptions
- **🔮 Future Sight**: Predict your cash flow for the next 30 days
- **🤖 Autonomous Agent**: Let AI handle your banking tasks

### Get Started

👈 **Use the sidebar** to navigate to different features!

---

### Quick Tips
- Start with the **Dashboard** to see your financial overview
- Try the **Voice Input** feature to ask questions naturally
- Use **Debt Optimizer** if you're juggling loans and investments
- Check **Future Sight** to avoid running out of money

---

*Built with ❤️ for Indian Gen Z students*
""")

# Footer
st.markdown("---")
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("🔒 **Secure**")
    st.caption("Your data is safe")
with col2:
    st.markdown("🚀 **Fast**")
    st.caption("Real-time insights")
with col3:
    st.markdown("🎯 **Smart**")
    st.caption("AI-powered advice")
