from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import Optional
import pandas as pd
from datetime import datetime, timedelta
import os

from backend.ai_service import ai_service

router = APIRouter()

# Pydantic models for request/response
class DebtOptimizeRequest(BaseModel):
    debt_amount: float
    interest_rate: float
    monthly_savings: float

class CrossBorderRequest(BaseModel):
    amount_inr: float
    target_currency: str

class DashboardStats(BaseModel):
    income: float
    expense: float
    savings: float
    financial_weather: str
    weather_emoji: str

class AIResponse(BaseModel):
    ai_response: str
    mode: str  # 'live' or 'mock'
    model: str  # 'gemini-1.5-pro' or 'mock-fallback'
    transcription: str  # What was transcribed from audio

class DebtOptimizeResponse(BaseModel):
    debt_payment: float
    investment: float
    strategy: str

class CrossBorderResponse(BaseModel):
    amount_inr: float
    target_currency: str
    standard_bank_fee: float
    standard_bank_total: float
    moneymate_fee: float
    moneymate_total: float
    savings: float

class CashflowPrediction(BaseModel):
    dates: list[str]
    balances: list[float]

# Helper function to load transactions
def load_transactions() -> pd.DataFrame:
    """Load transactions from CSV"""
    csv_path = "data/transactions.csv"
    if not os.path.exists(csv_path):
        raise HTTPException(status_code=500, detail="Transactions data not found")
    return pd.read_csv(csv_path)

@router.get("/dashboard-stats", response_model=DashboardStats)
async def get_dashboard_stats():
    """Calculate dashboard statistics and financial weather"""
    df = load_transactions()
    
    # Calculate totals
    income = df[df['type'] == 'Credit']['amount'].sum()
    expense = abs(df[df['type'] == 'Debit']['amount'].sum())
    savings = income - expense
    
    # Calculate savings rate
    savings_rate = (savings / income * 100) if income > 0 else 0
    
    # Determine financial weather
    if savings_rate > 30:
        weather = "Sunny ☀️ - Great job saving!"
        emoji = "☀️"
    elif savings_rate > 20:
        weather = "Partly Cloudy 🌤️ - Doing well!"
        emoji = "🌤️"
    elif savings_rate > 10:
        weather = "Cloudy ☁️ - Room for improvement"
        emoji = "☁️"
    else:
        weather = "Stormy ⛈️ - Time to budget!"
        emoji = "⛈️"
    
    return DashboardStats(
        income=round(income, 2),
        expense=round(expense, 2),
        savings=round(savings, 2),
        financial_weather=weather,
        weather_emoji=emoji
    )

@router.post("/analyze-voice", response_model=AIResponse)
async def analyze_voice(audio: UploadFile = File(...)):
    """
    Analyze voice input and provide AI-powered financial advice
    
    Note: This is a mock implementation. In production, integrate Google Speech-to-Text
    """
    try:
        # Mock transcription (in production, use Google Speech-to-Text)
        mock_transcriptions = [
            "How can I save more money?",
            "What are my biggest expenses?",
            "Should I invest or pay off debt?",
            "How much am I spending on food?",
            "Give me some budgeting tips",
            "How can I start investing?"
        ]
        
        import random
        transcribed_text = random.choice(mock_transcriptions)
        
        # Load transaction context
        df = load_transactions()
        # Limit context to last 10 transactions for better AI responses
        recent_transactions = df.tail(10)
        transaction_context = recent_transactions.to_string()
        
        # Get AI response (now returns a dict)
        try:
            ai_result = ai_service.analyze_financial_query(transcribed_text, transaction_context)
            
            return AIResponse(
                ai_response=ai_result["response"],
                mode=ai_result["mode"],
                model=ai_result["model"],
                transcription=transcribed_text
            )
        except Exception as ai_error:
            # Log the specific AI error
            print(f"❌ AI Service Error: {str(ai_error)}")
            print(f"   Error type: {type(ai_error).__name__}")
            import traceback
            traceback.print_exc()
            
            # Return a helpful error response
            raise HTTPException(
                status_code=500,
                detail=f"AI Service Error: {str(ai_error)}"
            )
            
    except HTTPException:
        raise
    except Exception as e:
        print(f"❌ Unexpected Error in analyze_voice: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error: {str(e)}"
        )

@router.post("/innovations/debt-optimize", response_model=DebtOptimizeResponse)
async def optimize_debt(request: DebtOptimizeRequest):
    """
    Calculate optimal debt payment vs investment allocation
    Uses Avalanche method for debt, SIP for investment
    """
    # Calculate minimum debt payment (assuming 24-month payoff target)
    min_debt_payment = request.debt_amount / 24
    
    # If interest rate is high (>10%), prioritize debt (Avalanche method)
    if request.interest_rate > 10:
        # Allocate 70% to debt, 30% to investment
        debt_payment = request.monthly_savings * 0.7
        investment = request.monthly_savings * 0.3
        strategy = "Avalanche Method: High interest rate detected. Prioritizing debt repayment!"
    else:
        # Balanced approach: 50-50
        debt_payment = request.monthly_savings * 0.5
        investment = request.monthly_savings * 0.5
        strategy = "Balanced Approach: Low interest rate. Splitting between debt and investment."
    
    return DebtOptimizeResponse(
        debt_payment=round(debt_payment, 2),
        investment=round(investment, 2),
        strategy=strategy
    )

@router.post("/innovations/cross-border", response_model=CrossBorderResponse)
async def cross_border_calculator(request: CrossBorderRequest):
    """
    Calculate forex markup loss vs Niyo-style card savings
    """
    # Exchange rates (mock - in production, use live API)
    exchange_rates = {
        "USD": 83.0,
        "EUR": 90.0,
        "GBP": 105.0,
        "AED": 22.6
    }
    
    if request.target_currency not in exchange_rates:
        raise HTTPException(status_code=400, detail="Unsupported currency")
    
    rate = exchange_rates[request.target_currency]
    
    # Standard bank: 3.5% markup + ₹100 transaction fee
    standard_markup = 0.035
    standard_fee = (request.amount_inr * standard_markup) + 100
    standard_total = request.amount_inr + standard_fee
    
    # MoneyMate/Niyo: 0% markup, minimal fee
    moneymate_fee = 0
    moneymate_total = request.amount_inr
    
    savings = standard_fee - moneymate_fee
    
    return CrossBorderResponse(
        amount_inr=request.amount_inr,
        target_currency=request.target_currency,
        standard_bank_fee=round(standard_fee, 2),
        standard_bank_total=round(standard_total, 2),
        moneymate_fee=round(moneymate_fee, 2),
        moneymate_total=round(moneymate_total, 2),
        savings=round(savings, 2)
    )

@router.post("/innovations/predict-cashflow", response_model=CashflowPrediction)
async def predict_cashflow():
    """
    Predict 30-day cash flow based on recurring expenses
    """
    df = load_transactions()
    
    # Calculate current balance
    income = df[df['type'] == 'Credit']['amount'].sum()
    expense = abs(df[df['type'] == 'Debit']['amount'].sum())
    current_balance = income - expense
    
    # Identify recurring expenses (subscriptions, rent, etc.)
    recurring_categories = ['Entertainment', 'Housing', 'Utilities']
    recurring_expenses = df[df['category'].isin(recurring_categories)]
    monthly_recurring = abs(recurring_expenses[recurring_expenses['type'] == 'Debit']['amount'].sum())
    
    # Average daily non-recurring expense
    non_recurring = df[~df['category'].isin(recurring_categories) & (df['type'] == 'Debit')]
    daily_expense = abs(non_recurring['amount'].sum()) / 30
    
    # Project 30 days
    dates = []
    balances = []
    balance = current_balance
    
    today = datetime.now()
    for day in range(31):
        date = today + timedelta(days=day)
        dates.append(date.strftime("%Y-%m-%d"))
        
        # Deduct daily expenses
        balance -= daily_expense
        
        # Deduct recurring expenses on specific days
        if day == 5:  # Subscriptions
            balance -= 617  # Netflix + Spotify + Prime
        if day == 1:  # Rent
            balance -= 8000
        if day == 15:  # Mid-month utilities
            balance -= 949  # Electricity + Mobile
        
        balances.append(round(balance, 2))
    
    return CashflowPrediction(dates=dates, balances=balances)
