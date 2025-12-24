import streamlit as st
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from frontend.utils import load_css

# Page config
st.set_page_config(
    page_title="Agent Launchpad - MoneyMate",
    page_icon="🤖",
    layout="wide"
)

# Load custom CSS
load_css()

# Header
st.title("🤖 Autonomous Agent Launchpad")
st.markdown("### Let AI Handle Your Banking Tasks 🚀")
st.markdown("---")

# Explanation
st.info("""
**What is an Autonomous Agent?** 

An AI agent that can perform banking tasks on your behalf - from checking balances to 
making payments, all in a secure sandbox environment.
""")

# Agent Features
st.subheader("🎯 What Can the Agent Do?")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    **✅ Account Management:**
    - Check account balance
    - View transaction history
    - Download statements
    - Update profile information
    """)
    
    st.markdown("""
    **💸 Payments & Transfers:**
    - Pay bills automatically
    - Schedule recurring payments
    - Transfer money between accounts
    - Send money to contacts
    """)

with col2:
    st.markdown("""
    **📊 Financial Analysis:**
    - Analyze spending patterns
    - Generate budget reports
    - Track savings goals
    - Identify cost-saving opportunities
    """)
    
    st.markdown("""
    **🔔 Smart Alerts:**
    - Low balance warnings
    - Unusual activity detection
    - Bill payment reminders
    - Savings milestone notifications
    """)

# Security Information
st.markdown("---")
st.subheader("🔒 Security & Privacy")

st.success("""
**Your Security is Our Priority:**

- 🔐 **Sandboxed Environment:** Agent runs in an isolated environment
- 🛡️ **Read-Only by Default:** Agent needs explicit permission for transactions
- 🔑 **Multi-Factor Authentication:** Every sensitive action requires verification
- 📝 **Audit Trail:** All agent actions are logged and reviewable
- ⏸️ **Pause Anytime:** You can stop the agent at any moment
""")

# Launch Section
st.markdown("---")
st.subheader("🚀 Launch Agent")

st.markdown("""
<div class="voice-container">
    <h2 style="color: #6200EA; margin-bottom: 10px;">🤖 Secure Agent Sandbox</h2>
    <p style="color: #6B7280; font-size: 1.1rem; margin-bottom: 20px;">
        Click below to launch the autonomous agent in a secure environment
    </p>
</div>
""", unsafe_allow_html=True)

# Agent Launch Button
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.link_button(
        "🚀 Launch Agent in Sandbox",
        "http://localhost:3000/agent-bank",
        type="primary",
        use_container_width=True
    )
    
    st.caption("⚠️ Note: This requires the React Agent to be running on port 3000")

# Alternative Actions
st.markdown("---")
st.subheader("⚡ Quick Actions")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("💰 Check Balance", use_container_width=True):
        st.info("Agent would check your balance here. (Demo mode)")

with col2:
    if st.button("📊 Analyze Spending", use_container_width=True):
        st.info("Agent would analyze your spending patterns. (Demo mode)")

with col3:
    if st.button("💸 Pay Bills", use_container_width=True):
        st.info("Agent would show pending bills. (Demo mode)")

# Demo Mode Information
st.markdown("---")
st.warning("""
**🎭 Demo Mode Active**

The autonomous agent feature is currently in development. The sandbox environment at 
`http://localhost:3000/agent-bank` is a placeholder for the full React-based agent interface.

**Coming Soon:**
- Full conversational AI interface
- Natural language banking commands
- Automated task scheduling
- Integration with multiple banks
- Voice-controlled operations
""")

# Educational Content
st.markdown("---")
st.subheader("📚 Learn About AI Agents")

with st.expander("What are Autonomous AI Agents?"):
    st.markdown("""
    **Autonomous AI Agents** are intelligent systems that can:
    
    1. **Understand** your financial goals and preferences
    2. **Plan** actions to achieve those goals
    3. **Execute** tasks on your behalf (with permission)
    4. **Learn** from your feedback to improve over time
    
    **Example:** 
    You tell the agent: "Pay my electricity bill when it's due"
    
    The agent will:
    - Monitor your bill due date
    - Check if you have sufficient balance
    - Pay the bill automatically
    - Send you a confirmation
    """)

with st.expander("How is this different from chatbots?"):
    st.markdown("""
    **Traditional Chatbots:**
    - Respond to specific commands
    - Can't take actions independently
    - Limited to predefined responses
    - No learning capability
    
    **Autonomous Agents:**
    - Understand context and intent
    - Can plan multi-step actions
    - Take initiative based on your goals
    - Learn and adapt to your preferences
    - Can integrate with multiple services
    
    **MoneyMate's Agent** combines both - conversational interface with autonomous capabilities!
    """)

with st.expander("Is it safe to let AI handle my money?"):
    st.markdown("""
    **Safety Measures:**
    
    1. **Sandbox Testing:** All new features tested in isolated environments
    2. **Transaction Limits:** Set maximum amounts for automatic transactions
    3. **Approval Workflows:** High-value transactions require your approval
    4. **Audit Logs:** Every action is recorded and reviewable
    5. **Kill Switch:** Instantly disable agent access
    6. **Encryption:** All data encrypted in transit and at rest
    
    **Best Practices:**
    - Start with small, low-risk tasks
    - Review agent actions regularly
    - Set conservative limits initially
    - Never share your authentication credentials
    - Use multi-factor authentication
    
    **Remember:** You're always in control. The agent is a tool to help you, not replace you!
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #6B7280; padding: 20px;">
    <p>🤖 <strong>MoneyMate Agent</strong> - Your 24/7 Financial Assistant</p>
    <p style="font-size: 0.9rem;">Powered by Advanced AI • Secured by Design • Built for Gen Z</p>
</div>
""", unsafe_allow_html=True)
