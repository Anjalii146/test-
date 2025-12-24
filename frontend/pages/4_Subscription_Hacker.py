import streamlit as st
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from frontend.utils import load_css
import time

# Page config
st.set_page_config(
    page_title="Subscription Hacker - MoneyMate",
    page_icon="📺",
    layout="wide"
)

# Load custom CSS
load_css()

# Header
st.title("📺 Subscription Hacker")
st.markdown("### Let AI Negotiate Your Subscriptions! 🤖")
st.markdown("---")

# Explanation
st.info("""
**How it works:** MoneyMate detects your active subscriptions and can negotiate better rates or 
help you cancel unused ones. Save hundreds every month!
""")

# Detected Subscriptions (from transaction data)
st.subheader("🔍 Detected Subscriptions")

subscriptions = [
    {
        "name": "Netflix",
        "amount": 199,
        "frequency": "Monthly",
        "status": "Active",
        "icon": "🎬"
    },
    {
        "name": "Spotify Premium",
        "amount": 119,
        "frequency": "Monthly",
        "status": "Active",
        "icon": "🎵"
    },
    {
        "name": "Amazon Prime",
        "amount": 299,
        "frequency": "Monthly",
        "status": "Active",
        "icon": "📦"
    }
]

# Display subscriptions
col1, col2, col3 = st.columns(3)

for idx, sub in enumerate(subscriptions):
    with [col1, col2, col3][idx]:
        st.markdown(f"""
        <div class="card-purple">
            <h2 style="margin: 0;">{sub['icon']}</h2>
            <h3 style="color: #5B21B6; margin: 10px 0;">{sub['name']}</h3>
            <h2 style="color: #5B21B6; margin: 10px 0;">₹{sub['amount']}</h2>
            <p style="color: #6B7280; margin: 0;">{sub['frequency']}</p>
            <p style="color: #10B981; margin: 5px 0; font-weight: 600;">{sub['status']}</p>
        </div>
        """, unsafe_allow_html=True)

# Total calculation
total_monthly = sum(sub['amount'] for sub in subscriptions)
total_yearly = total_monthly * 12

st.markdown("---")

col1, col2 = st.columns(2)
with col1:
    st.metric("💰 Monthly Total", f"₹{total_monthly}")
with col2:
    st.metric("📅 Yearly Total", f"₹{total_yearly}")

# Negotiation Section
st.markdown("---")
st.subheader("🤖 AI Negotiation Bot")

st.markdown("""
Select a subscription below and let our AI bot negotiate on your behalf. We'll contact customer care 
and try to get you:
- Better rates
- Free trial extensions
- Loyalty discounts
- Cancellation retention offers
""")

selected_sub = st.selectbox(
    "Choose a subscription to negotiate:",
    options=[sub['name'] for sub in subscriptions]
)

negotiate_button = st.button("🚀 Negotiate for Me!", type="primary", use_container_width=True)

# Negotiation Simulation
if negotiate_button:
    st.markdown("---")
    st.subheader(f"🤖 Negotiating {selected_sub}...")
    
    # Create a container for the chat log
    chat_container = st.container()
    
    # Simulated conversation
    messages = [
        ("🤖 Bot", "Connecting to customer care..."),
        ("📞 System", "Call connected!"),
        ("🤖 Bot", f"Hello, I'm calling about my {selected_sub} subscription."),
        ("👤 Agent", "Hello! How can I help you today?"),
        ("🤖 Bot", "I've been a loyal customer for 2 years. I'd like to discuss my subscription rate."),
        ("👤 Agent", "Let me check your account... I see you've been with us for a while!"),
        ("🤖 Bot", "I'm considering canceling due to budget constraints. Any retention offers?"),
        ("👤 Agent", "I can offer you 20% off for the next 6 months!"),
        ("🤖 Bot", "That sounds great! Can we make it 25% for a year?"),
        ("👤 Agent", "Let me speak with my supervisor..."),
        ("👤 Agent", "Good news! I can offer 25% off for 6 months. Deal?"),
        ("🤖 Bot", "Perfect! Thank you so much!"),
        ("✅ System", "Negotiation successful! You'll save ₹30/month for 6 months = ₹180 total!")
    ]
    
    # Display messages one by one
    with chat_container:
        for speaker, message in messages:
            time.sleep(0.5)  # Simulate real-time conversation
            
            if "Bot" in speaker or "System" in speaker:
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #6200EA 0%, #7C3AED 100%); 
                            color: white; border-radius: 15px; padding: 15px; margin: 10px 0;">
                    <strong>{speaker}:</strong> {message}
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div style="background: #F3F4F6; color: #1F2937; border-radius: 15px; 
                            padding: 15px; margin: 10px 0; border: 2px solid #E5E7EB;">
                    <strong>{speaker}:</strong> {message}
                </div>
                """, unsafe_allow_html=True)
    
    # Success message
    st.success("🎉 Negotiation Complete! Check your email for confirmation.")
    st.balloons()

# Tips Section
st.markdown("---")
st.subheader("💡 Subscription Management Tips")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    **🎯 Audit Regularly**
    
    Review your subscriptions every 3 months. Cancel what you don't use.
    """)
    
    st.markdown("""
    **💰 Bundle & Save**
    
    Look for family plans or bundles to share costs with friends.
    """)

with col2:
    st.markdown("""
    **📅 Annual Plans**
    
    Annual subscriptions are usually 20-30% cheaper than monthly.
    """)
    
    st.markdown("""
    **🔄 Rotate Services**
    
    Subscribe to one streaming service at a time, not all at once!
    """)

# Educational Content
st.markdown("---")
st.subheader("📚 Did You Know?")

with st.expander("Average Indian spends ₹2000+/month on subscriptions"):
    st.markdown("""
    According to recent surveys:
    - Average Gen Z user has 4-6 active subscriptions
    - 40% of subscriptions go unused
    - People forget about 30% of their subscriptions
    - You can save ₹500-1000/month by optimizing
    
    **MoneyMate helps you track and optimize all of them!**
    """)

with st.expander("Best practices for subscription management"):
    st.markdown("""
    1. **Set calendar reminders** before renewal dates
    2. **Use virtual cards** for free trials (easy to cancel)
    3. **Share family plans** with trusted friends
    4. **Negotiate annually** - companies want to retain customers
    5. **Track everything** - Use apps like MoneyMate!
    """)
