import streamlit as st
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from frontend.utils import load_css, api
import plotly.graph_objects as go

# Page config
st.set_page_config(
    page_title="Debt Strategy - MoneyMate",
    page_icon="💳",
    layout="wide"
)

# Load custom CSS
load_css()

# Header
st.title("💳 Debt Optimizer")
st.markdown("### Should You Pay Debt or Invest? Let's Find Out! 🤔")
st.markdown("---")

# Explanation
st.info("""
**How it works:** We use the **Avalanche Method** for high-interest debt (>10%) and a **Balanced Approach** for low-interest debt.
This ensures you're making the smartest financial decision based on your situation.
""")

# Input Section
st.subheader("📝 Enter Your Details")

col1, col2 = st.columns(2)

with col1:
    debt_amount = st.number_input(
        "💰 Total Debt Amount (₹)",
        min_value=0,
        max_value=1000000,
        value=50000,
        step=1000,
        help="Enter your total outstanding debt"
    )
    
    interest_rate = st.slider(
        "📊 Interest Rate (%)",
        min_value=0.0,
        max_value=30.0,
        value=12.0,
        step=0.5,
        help="Annual interest rate on your debt"
    )

with col2:
    monthly_savings = st.number_input(
        "💵 Monthly Savings Available (₹)",
        min_value=0,
        max_value=100000,
        value=5000,
        step=500,
        help="How much can you save/invest each month?"
    )
    
    st.markdown("<br>", unsafe_allow_html=True)
    optimize_button = st.button("🚀 Optimize My Strategy", type="primary", use_container_width=True)

# Results Section
if optimize_button:
    with st.spinner("🧮 Calculating optimal strategy..."):
        result = api.optimize_debt(debt_amount, interest_rate, monthly_savings)
        
        if result:
            st.markdown("---")
            st.success(f"**Strategy:** {result['strategy']}")
            
            # Display allocation
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric(
                    "💳 Debt Payment",
                    f"₹{result['debt_payment']:,.0f}",
                    delta="per month"
                )
            
            with col2:
                st.metric(
                    "📈 Investment (SIP)",
                    f"₹{result['investment']:,.0f}",
                    delta="per month"
                )
            
            # Pie Chart
            st.markdown("---")
            st.subheader("📊 Your Monthly Allocation")
            
            fig = go.Figure(data=[go.Pie(
                labels=['Debt Payment', 'Investment'],
                values=[result['debt_payment'], result['investment']],
                hole=0.4,
                marker=dict(
                    colors=['#EF4444', '#10B981'],
                    line=dict(color='white', width=2)
                ),
                textfont=dict(size=16, color='white'),
                textposition='inside',
                textinfo='label+percent'
            )])
            
            fig.update_layout(
                title=dict(
                    text=f"Monthly Allocation: ₹{monthly_savings:,.0f}",
                    font=dict(size=20, color='#1F2937', family='Inter')
                ),
                showlegend=True,
                height=400,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(family='Inter', size=14)
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Additional Insights
            st.markdown("---")
            st.subheader("💡 Insights")
            
            if interest_rate > 10:
                st.warning("""
                **High Interest Alert!** 🚨
                
                Your debt has a high interest rate. We recommend prioritizing debt payment to avoid 
                accumulating more interest. Once you've paid off high-interest debt, you can focus more on investing.
                """)
            else:
                st.info("""
                **Balanced Approach** ⚖️
                
                Your interest rate is manageable. A 50-50 split allows you to build wealth through investments 
                while steadily paying down debt. Consider increasing investment allocation if you have emergency savings.
                """)
            
            # Projection
            months_to_payoff = debt_amount / result['debt_payment'] if result['debt_payment'] > 0 else 0
            total_investment = result['investment'] * months_to_payoff
            
            col1, col2 = st.columns(2)
            with col1:
                st.metric("⏱️ Estimated Payoff Time", f"{months_to_payoff:.0f} months")
            with col2:
                st.metric("💰 Investment Growth", f"₹{total_investment:,.0f}")
        else:
            st.error("Could not calculate optimization. Make sure the backend is running.")

# Educational Content
st.markdown("---")
st.subheader("📚 Learn More")

with st.expander("What is the Avalanche Method?"):
    st.markdown("""
    The **Debt Avalanche Method** focuses on paying off debts with the highest interest rates first.
    This minimizes the total interest you pay over time.
    
    **Example:** If you have a credit card at 18% and a personal loan at 10%, pay off the credit card first!
    """)

with st.expander("What is a SIP?"):
    st.markdown("""
    **Systematic Investment Plan (SIP)** is a method of investing a fixed amount regularly in mutual funds.
    
    **Benefits:**
    - Rupee cost averaging
    - Disciplined investing
    - Power of compounding
    - Low minimum investment
    """)

with st.expander("When should I prioritize investing over debt?"):
    st.markdown("""
    Consider prioritizing investing when:
    - Your debt interest rate is low (<8%)
    - You have emergency savings (3-6 months expenses)
    - Your employer offers matching contributions
    - You're young and have time for compound growth
    
    **Remember:** There's no one-size-fits-all answer. Balance is key!
    """)
