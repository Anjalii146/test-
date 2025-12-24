import streamlit as st
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from frontend.utils import load_css, api
import plotly.graph_objects as go

# Page config
st.set_page_config(
    page_title="Forex Saver - MoneyMate",
    page_icon="🌍",
    layout="wide"
)

# Load custom CSS
load_css()

# Header
st.title("🌍 Cross-Border Payment Saver")
st.markdown("### Stop Losing Money on Forex Fees! 💸")
st.markdown("---")

# Explanation
st.info("""
**Did you know?** Traditional banks charge 3-5% markup on forex transactions plus hidden fees!
MoneyMate shows you how much you can save with zero-markup cards like Niyo.
""")

# Input Section
st.subheader("💱 Calculate Your Savings")

col1, col2 = st.columns(2)

with col1:
    amount_inr = st.number_input(
        "💰 Amount in INR (₹)",
        min_value=100,
        max_value=10000000,
        value=10000,
        step=1000,
        help="How much do you want to send/spend abroad?"
    )

with col2:
    target_currency = st.selectbox(
        "🌐 Target Currency",
        options=["USD", "EUR", "GBP", "AED"],
        help="Select the currency you need"
    )
    
    currency_names = {
        "USD": "🇺🇸 US Dollar",
        "EUR": "🇪🇺 Euro",
        "GBP": "🇬🇧 British Pound",
        "AED": "🇦🇪 UAE Dirham"
    }
    st.caption(currency_names[target_currency])

calculate_button = st.button("💡 Calculate Savings", type="primary", use_container_width=True)

# Results Section
if calculate_button:
    with st.spinner("🧮 Calculating savings..."):
        result = api.calculate_cross_border(amount_inr, target_currency)
        
        if result:
            st.markdown("---")
            
            # Highlight savings
            st.success(f"### 🎉 You Can Save ₹{result['savings']:,.0f}!")
            
            # Comparison Cards
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown(f"""
                <div class="card-yellow">
                    <h3 style="color: #92400E; margin: 0;">🏦 Standard Bank</h3>
                    <h2 style="color: #92400E; margin: 10px 0;">₹{result['standard_bank_total']:,.0f}</h2>
                    <p style="color: #6B7280; margin: 0;">Fees: ₹{result['standard_bank_fee']:,.0f} (3.5% + ₹100)</p>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div class="card-green">
                    <h3 style="color: #065F46; margin: 0;">💎 MoneyMate Way</h3>
                    <h2 style="color: #065F46; margin: 10px 0;">₹{result['moneymate_total']:,.0f}</h2>
                    <p style="color: #6B7280; margin: 0;">Fees: ₹{result['moneymate_fee']:,.0f} (0% markup!)</p>
                </div>
                """, unsafe_allow_html=True)
            
            # Bar Chart Comparison
            st.markdown("---")
            st.subheader("📊 Visual Comparison")
            
            fig = go.Figure()
            
            # Standard Bank
            fig.add_trace(go.Bar(
                name='Standard Bank',
                x=['Total Cost'],
                y=[result['standard_bank_total']],
                marker=dict(color='#F59E0B'),
                text=[f"₹{result['standard_bank_total']:,.0f}"],
                textposition='outside',
                textfont=dict(size=16, color='#92400E', family='Inter')
            ))
            
            # MoneyMate
            fig.add_trace(go.Bar(
                name='MoneyMate Way',
                x=['Total Cost'],
                y=[result['moneymate_total']],
                marker=dict(color='#10B981'),
                text=[f"₹{result['moneymate_total']:,.0f}"],
                textposition='outside',
                textfont=dict(size=16, color='#065F46', family='Inter')
            ))
            
            fig.update_layout(
                title=dict(
                    text=f"Cost Comparison for ₹{amount_inr:,.0f}",
                    font=dict(size=20, color='#1F2937', family='Inter')
                ),
                barmode='group',
                height=400,
                showlegend=True,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(family='Inter', size=14),
                yaxis=dict(
                    title="Total Cost (₹)",
                    gridcolor='#E5E7EB'
                )
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Insights
            st.markdown("---")
            st.subheader("💡 Why Are You Losing Money?")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("""
                **🏦 Traditional Banks:**
                - 3-5% forex markup
                - Hidden transaction fees
                - Poor exchange rates
                - Additional service charges
                """)
            
            with col2:
                st.markdown("""
                **💎 Zero-Markup Cards (Niyo, Fi):**
                - 0% forex markup
                - Interbank exchange rates
                - Minimal/no transaction fees
                - Transparent pricing
                """)
            
            # Recommendation
            st.success(f"""
            **💡 Recommendation:** For international transactions of ₹{amount_inr:,.0f}, use a zero-markup 
            forex card to save ₹{result['savings']:,.0f}. Over a year, this could save you thousands!
            """)
        else:
            st.error("Could not calculate savings. Make sure the backend is running.")

# Educational Content
st.markdown("---")
st.subheader("📚 Learn More About Forex")

with st.expander("What is Forex Markup?"):
    st.markdown("""
    **Forex Markup** is the additional percentage banks charge over the actual exchange rate.
    
    **Example:**
    - Actual USD rate: ₹83
    - Bank's rate: ₹85.90 (3.5% markup)
    - You lose: ₹2.90 per dollar!
    
    For ₹10,000, that's ₹350 in hidden fees! 😱
    """)

with st.expander("Best Cards for International Payments"):
    st.markdown("""
    **Recommended Zero-Markup Cards:**
    
    1. **Niyo Global Card** 🌟
       - 0% forex markup
       - No joining/annual fees
       - Works in 150+ countries
    
    2. **Fi Money Card**
       - 0% forex markup
       - Instant virtual card
       - Great for online shopping
    
    3. **Jupiter Edge CSB Card**
       - 0% forex markup
       - Cashback on transactions
       - Free ATM withdrawals
    """)

with st.expander("Tips for International Transactions"):
    st.markdown("""
    **Pro Tips:** 💡
    
    1. **Always pay in local currency** - Never choose INR conversion at checkout
    2. **Use zero-markup cards** - Save 3-5% on every transaction
    3. **Avoid airport exchanges** - Worst rates possible
    4. **Plan ahead** - Get your forex card before traveling
    5. **Track exchange rates** - Use apps to find the best time to load money
    """)
