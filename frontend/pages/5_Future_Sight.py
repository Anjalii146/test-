import streamlit as st
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from frontend.utils import load_css, api
import plotly.graph_objects as go

# Page config
st.set_page_config(
    page_title="Future Sight - MoneyMate",
    page_icon="🔮",
    layout="wide"
)

# Load custom CSS
load_css()

# Header
st.title("🔮 Cash Flow Guardian")
st.markdown("### See Your Financial Future - Next 30 Days 📊")
st.markdown("---")

# Explanation
st.info("""
**How it works:** We analyze your recurring expenses and spending patterns to predict your 
account balance for the next 30 days. Stay ahead of cash crunches!
""")

# Predict button
predict_button = st.button("🔮 Predict My Cash Flow", type="primary", use_container_width=True)

if predict_button:
    with st.spinner("🔮 Analyzing your spending patterns..."):
        result = api.predict_cashflow()
        
        if result:
            dates = result['dates']
            balances = result['balances']
            
            # Check if balance goes negative
            min_balance = min(balances)
            has_negative = min_balance < 0
            
            # Display current vs future balance
            st.markdown("---")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric(
                    "💰 Current Balance",
                    f"₹{balances[0]:,.0f}",
                    delta="Today"
                )
            
            with col2:
                st.metric(
                    "📅 Balance in 30 Days",
                    f"₹{balances[-1]:,.0f}",
                    delta=f"₹{balances[-1] - balances[0]:,.0f}"
                )
            
            with col3:
                if has_negative:
                    st.metric(
                        "⚠️ Lowest Point",
                        f"₹{min_balance:,.0f}",
                        delta="Warning!"
                    )
                else:
                    st.metric(
                        "✅ Status",
                        "Safe",
                        delta="No issues"
                    )
            
            # Line Chart
            st.markdown("---")
            st.subheader("📈 30-Day Cash Flow Projection")
            
            # Determine line color based on balance
            line_colors = []
            for balance in balances:
                if balance < 0:
                    line_colors.append('#EF4444')  # Red
                elif balance < 2000:
                    line_colors.append('#F59E0B')  # Yellow/Orange
                else:
                    line_colors.append('#10B981')  # Green
            
            fig = go.Figure()
            
            # Add the main line
            fig.add_trace(go.Scatter(
                x=dates,
                y=balances,
                mode='lines+markers',
                name='Projected Balance',
                line=dict(
                    color='#6200EA',
                    width=3
                ),
                marker=dict(
                    size=6,
                    color=line_colors,
                    line=dict(color='white', width=1)
                ),
                fill='tozeroy',
                fillcolor='rgba(98, 0, 234, 0.1)',
                hovertemplate='<b>Date:</b> %{x}<br><b>Balance:</b> ₹%{y:,.0f}<extra></extra>'
            ))
            
            # Add zero line
            fig.add_hline(
                y=0,
                line_dash="dash",
                line_color="red",
                annotation_text="Zero Balance Line",
                annotation_position="right"
            )
            
            # Add warning zone if balance goes negative
            if has_negative:
                fig.add_hrect(
                    y0=min_balance,
                    y1=0,
                    fillcolor="red",
                    opacity=0.1,
                    line_width=0,
                    annotation_text="Danger Zone",
                    annotation_position="left"
                )
            
            fig.update_layout(
                title=dict(
                    text="Your Financial Forecast",
                    font=dict(size=20, color='#1F2937', family='Inter')
                ),
                xaxis=dict(
                    title="Date",
                    gridcolor='#E5E7EB',
                    tickangle=-45
                ),
                yaxis=dict(
                    title="Balance (₹)",
                    gridcolor='#E5E7EB'
                ),
                height=500,
                hovermode='x unified',
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='white',
                font=dict(family='Inter', size=12)
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Insights and Warnings
            st.markdown("---")
            st.subheader("💡 Insights & Recommendations")
            
            if has_negative:
                # Find when balance goes negative
                negative_day = next(i for i, b in enumerate(balances) if b < 0)
                negative_date = dates[negative_day]
                
                st.error(f"""
                **⚠️ Cash Flow Alert!**
                
                Your balance is projected to go negative on **{negative_date}** (Day {negative_day + 1}).
                
                **Immediate Actions:**
                - Reduce non-essential spending
                - Delay large purchases
                - Consider a side gig for extra income
                - Review and cancel unused subscriptions
                """)
            elif balances[-1] < balances[0]:
                st.warning(f"""
                **📉 Declining Balance**
                
                Your balance is decreasing. You're spending more than you're earning.
                
                **Suggestions:**
                - Track daily expenses more carefully
                - Set a strict budget for food and entertainment
                - Look for ways to increase income
                """)
            else:
                st.success(f"""
                **✅ Healthy Cash Flow!**
                
                Your balance is stable or growing. Great job managing your finances!
                
                **Keep it up by:**
                - Maintaining your current spending habits
                - Building an emergency fund
                - Consider investing surplus funds
                """)
            
            # Breakdown of upcoming expenses
            st.markdown("---")
            st.subheader("📅 Upcoming Major Expenses")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown("""
                <div class="card-yellow">
                    <h4 style="color: #92400E; margin: 0;">Day 1</h4>
                    <h3 style="color: #92400E; margin: 10px 0;">Hostel Rent</h3>
                    <h2 style="color: #92400E; margin: 10px 0;">₹8,000</h2>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown("""
                <div class="card-blue">
                    <h4 style="color: #1E40AF; margin: 0;">Day 5</h4>
                    <h3 style="color: #1E40AF; margin: 10px 0;">Subscriptions</h3>
                    <h2 style="color: #1E40AF; margin: 10px 0;">₹617</h2>
                </div>
                """, unsafe_allow_html=True)
            
            with col3:
                st.markdown("""
                <div class="card-purple">
                    <h4 style="color: #5B21B6; margin: 0;">Day 15</h4>
                    <h3 style="color: #5B21B6; margin: 10px 0;">Utilities</h3>
                    <h2 style="color: #5B21B6; margin: 10px 0;">₹949</h2>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.error("Could not predict cash flow. Make sure the backend is running.")

# Educational Content
st.markdown("---")
st.subheader("📚 Understanding Cash Flow")

with st.expander("What is Cash Flow?"):
    st.markdown("""
    **Cash Flow** is the movement of money in and out of your account.
    
    - **Positive Cash Flow:** More money coming in than going out ✅
    - **Negative Cash Flow:** More money going out than coming in ❌
    
    Managing cash flow is crucial to avoid overdrafts and maintain financial health.
    """)

with st.expander("How to Improve Cash Flow"):
    st.markdown("""
    **Increase Income:**
    - Take on freelance projects
    - Sell unused items
    - Start a side hustle
    - Ask for a raise/stipend increase
    
    **Reduce Expenses:**
    - Cut unnecessary subscriptions
    - Cook at home instead of ordering
    - Use public transport
    - Buy generic brands
    - Share costs with roommates
    """)

with st.expander("Emergency Fund Basics"):
    st.markdown("""
    An **Emergency Fund** is money set aside for unexpected expenses.
    
    **How much do you need?**
    - Minimum: 3 months of expenses
    - Ideal: 6 months of expenses
    - For students: At least ₹10,000-20,000
    
    **Where to keep it?**
    - High-interest savings account
    - Liquid mutual funds
    - Fixed deposits (with premature withdrawal option)
    
    **Never invest emergency funds in stocks or crypto!**
    """)
