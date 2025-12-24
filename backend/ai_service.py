import os
from typing import Optional
import json

class VertexAIService:
    """Service for interacting with Vertex AI Gemini 1.5 Pro"""
    
    def __init__(self, service_account_path: str = "assets/service_account.json"):
        self.service_account_path = os.path.abspath(service_account_path)
        self.initialized = False
        self.project_id = None
        self.location = "us-central1"
        
        # Try to initialize Vertex AI
        self._initialize()
    
    def _initialize(self):
        """Initialize Vertex AI with service account"""
        try:
            # Check if service account file exists
            if not os.path.exists(self.service_account_path):
                raise Exception(f"Service account file not found at {self.service_account_path}")
            
            # Load service account to get project ID
            with open(self.service_account_path, 'r') as f:
                service_account = json.load(f)
                self.project_id = service_account.get("project_id")
            
            if not self.project_id:
                raise Exception("project_id not found in service account JSON")
            
            # Set environment variable for authentication
            os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = self.service_account_path
            
            # Import and initialize Vertex AI
            try:
                from google.cloud import aiplatform
                
                aiplatform.init(
                    project=self.project_id,
                    location=self.location
                )
                
                self.initialized = True
                print(f"\n{'='*60}")
                print(f"✅ Vertex AI initialized successfully!")
                print(f"   Project: {self.project_id}")
                print(f"   Location: {self.location}")
                print(f"   Model: Gemini 1.5 Pro")
                print(f"   Service Account: {service_account.get('client_email', 'N/A')}")
                print(f"{'='*60}\n")
                
            except ImportError as e:
                raise Exception(f"google-cloud-aiplatform not installed. Run: pip install google-cloud-aiplatform")
            except Exception as e:
                raise Exception(f"Could not initialize Vertex AI: {str(e)}")
                
        except Exception as e:
            print(f"\n{'='*60}")
            print(f"❌ CRITICAL ERROR: Vertex AI initialization failed!")
            print(f"   Error: {str(e)}")
            print(f"   Check your service account credentials")
            print(f"   Path: {self.service_account_path}")
            print(f"{'='*60}\n")
            raise
    
    def analyze_financial_query(self, query_text: str, transaction_context: str) -> dict:
        """
        Analyze a financial query using Gemini 1.5 Pro
        
        Args:
            query_text: The user's question/query
            transaction_context: CSV data as context
            
        Returns:
            dict with 'response' and 'mode' keys
        """
        if not self.initialized:
            raise Exception("Vertex AI is not initialized. Check service account credentials.")
        
        try:
            from vertexai.generative_models import GenerativeModel, GenerationConfig
            
            model = GenerativeModel("gemini-1.5-pro")
            
            # Gen Z friendly system prompt
            prompt = f"""You are MoneyMate, a witty and helpful financial advisor for Gen Z students in India. 🎓💰

**User's Recent Transactions:**
{transaction_context}

**User's Question:** {query_text}

**Instructions:**
- Be conversational and use Gen Z slang (Arey, Bhai, Yaar, etc.)
- Use emojis to make it engaging 
- Keep response under 100 words
- Give actionable, practical advice
- Be encouraging but honest
- Reference their actual spending if relevant

Respond now:"""

            # Configure generation
            generation_config = GenerationConfig(
                temperature=0.7,
                top_p=0.8,
                top_k=40,
                max_output_tokens=200,
            )
            
            response = model.generate_content(
                prompt,
                generation_config=generation_config
            )
            
            return {
                "response": response.text,
                "mode": "live",
                "model": "gemini-1.5-pro"
            }
            
        except Exception as e:
            print(f"❌ Error calling Vertex AI: {e}")
            raise Exception(f"Vertex AI error: {str(e)}")

# Global instance
ai_service = VertexAIService()
