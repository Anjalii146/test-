# Vertex AI Integration Guide

## Current Status

MoneyMate is configured to work with Google Cloud Vertex AI (Gemini 1.5 Pro) but currently runs in **Mock Mode** because the service account file is a placeholder.

## How to Enable Live AI Responses

### Step 1: Get Google Cloud Service Account

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the **Vertex AI API**
4. Go to **IAM & Admin** → **Service Accounts**
5. Click **Create Service Account**
6. Give it a name (e.g., "moneymate-ai")
7. Grant it the **Vertex AI User** role
8. Click **Create Key** → **JSON**
9. Download the JSON file

### Step 2: Replace the Placeholder

1. Open the downloaded JSON file
2. Replace the contents of `d:\moneymate2.0\assets\service_account.json` with your actual credentials
3. **IMPORTANT**: Never commit this file to Git! It's already in `.gitignore`

### Step 3: Restart the Backend

```bash
# Stop the current backend (Ctrl+C)
# Then restart it
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8001 --reload
```

You should see:
```
============================================================
✅ Vertex AI initialized successfully!
   Project: your-actual-project-id
   Location: us-central1
   Model: Gemini 1.5 Pro
============================================================
```

### Step 4: Test the Integration

1. Go to the Dashboard page
2. Click the voice input button
3. Record a question
4. Look for the indicator: **🤖 Live AI** instead of **💭 Mock Mode**

## What Changes When Live?

### Mock Mode (Current)
- Pre-written responses based on keywords
- No actual AI processing
- Fast but generic

### Live Mode (With Credentials)
- Real Gemini 1.5 Pro AI responses
- Context-aware financial advice
- Personalized to your actual transactions
- Gen Z tone with emojis
- More intelligent and helpful

## Troubleshooting

### "Service account appears to be a placeholder"
- You haven't replaced the file yet
- Make sure the JSON contains real credentials, not "your-project-id"

### "google-cloud-aiplatform not installed"
```bash
pip install google-cloud-aiplatform
```

### "Could not initialize Vertex AI"
- Check that Vertex AI API is enabled in your Google Cloud project
- Verify the service account has the correct permissions
- Ensure the JSON file is valid

## Security Best Practices

1. **Never commit** `service_account.json` to version control
2. **Use environment variables** in production
3. **Rotate keys** regularly
4. **Limit permissions** to only what's needed (Vertex AI User)
5. **Monitor usage** in Google Cloud Console to avoid unexpected charges

## Cost Considerations

- Gemini 1.5 Pro has a free tier
- After free tier: ~$0.00025 per 1K characters
- For typical student usage: <$1/month
- Monitor at: https://console.cloud.google.com/billing

---

**Current Mode**: 💭 Mock Mode  
**To Enable Live AI**: Follow steps above to replace service account JSON
