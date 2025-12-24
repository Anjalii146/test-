import pandas as pd
from datetime import datetime, timedelta
import random

def generate_transactions():
    """Generate 20 realistic transactions for a Gen Z student"""
    
    # Transaction templates for Gen Z student
    transactions = []
    
    # Income transactions
    income_sources = [
        {"description": "Monthly Stipend", "amount": 15000, "category": "Income"},
        {"description": "Freelance Project Payment", "amount": 8000, "category": "Income"},
        {"description": "Part-time Job Salary", "amount": 5000, "category": "Income"},
    ]
    
    # Expense transactions
    expense_sources = [
        {"description": "Netflix Subscription", "amount": -199, "category": "Entertainment"},
        {"description": "Spotify Premium", "amount": -119, "category": "Entertainment"},
        {"description": "Amazon Prime", "amount": -299, "category": "Entertainment"},
        {"description": "Starbucks Coffee", "amount": -450, "category": "Food"},
        {"description": "Zomato Order", "amount": -380, "category": "Food"},
        {"description": "Swiggy Dinner", "amount": -420, "category": "Food"},
        {"description": "Hostel Rent", "amount": -8000, "category": "Housing"},
        {"description": "Electricity Bill", "amount": -650, "category": "Utilities"},
        {"description": "Mobile Recharge", "amount": -299, "category": "Utilities"},
        {"description": "Myntra Shopping", "amount": -1200, "category": "Shopping"},
        {"description": "Book Purchase", "amount": -450, "category": "Education"},
        {"description": "Uber Ride", "amount": -180, "category": "Transport"},
        {"description": "Metro Card Recharge", "amount": -500, "category": "Transport"},
        {"description": "Gym Membership", "amount": -1000, "category": "Health"},
        {"description": "Movie Tickets", "amount": -600, "category": "Entertainment"},
        {"description": "Cafe Study Session", "amount": -250, "category": "Food"},
        {"description": "Online Course", "amount": -999, "category": "Education"},
    ]
    
    # Generate dates for last 30 days
    end_date = datetime.now()
    start_date = end_date - timedelta(days=30)
    
    # Add income transactions
    for i, income in enumerate(income_sources):
        date = start_date + timedelta(days=i*10)
        transactions.append({
            "date": date.strftime("%Y-%m-%d"),
            "description": income["description"],
            "amount": income["amount"],
            "category": income["category"],
            "type": "Credit"
        })
    
    # Add expense transactions (randomly distributed)
    selected_expenses = random.sample(expense_sources, 17)  # Total 20 transactions
    for i, expense in enumerate(selected_expenses):
        days_offset = random.randint(0, 30)
        date = start_date + timedelta(days=days_offset)
        transactions.append({
            "date": date.strftime("%Y-%m-%d"),
            "description": expense["description"],
            "amount": expense["amount"],
            "category": expense["category"],
            "type": "Debit"
        })
    
    # Create DataFrame and sort by date
    df = pd.DataFrame(transactions)
    df = df.sort_values("date").reset_index(drop=True)
    
    return df

def save_transactions(filepath="data/transactions.csv"):
    """Generate and save transactions to CSV"""
    df = generate_transactions()
    df.to_csv(filepath, index=False)
    print(f"✅ Generated {len(df)} transactions and saved to {filepath}")
    return df

if __name__ == "__main__":
    save_transactions()
