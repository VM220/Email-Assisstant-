"""
LLM Service - Handles all LLM API interactions
Supports: OpenAI, Groq (free), and other OpenAI-compatible APIs
"""
import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class LLMService:
    def __init__(self):
        # Determine which provider to use
        provider = os.getenv('LLM_PROVIDER', 'groq').lower()  # Default to Groq (free)
        
        if provider == 'groq':
            # Groq - FREE and FAST!
            api_key = os.getenv('GROQ_API_KEY')
            if not api_key:
                raise ValueError("GROQ_API_KEY not found. Get free key at: https://console.groq.com")
            self.client = OpenAI(
                api_key=api_key,
                base_url="https://api.groq.com/openai/v1"
            )
            self.model = os.getenv('GROQ_MODEL', 'llama-3.3-70b-versatile')  # Latest and best
            
        elif provider == 'openai':
            # OpenAI - Paid
            api_key = os.getenv('OPENAI_API_KEY')
            if not api_key:
                raise ValueError("OPENAI_API_KEY not found in environment variables")
            self.client = OpenAI(api_key=api_key)
            self.model = os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo')
            
        else:
            raise ValueError(f"Unsupported provider: {provider}. Use 'groq' or 'openai'")
    
    def generate_completion(self, prompt, email_content, temperature=0.7):
        """
        Generate LLM completion for email processing
        
        Args:
            prompt: The system prompt defining the task
            email_content: The email text to process
            temperature: Creativity level (0-1)
        
        Returns:
            str: LLM response
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": prompt},
                    {"role": "user", "content": email_content}
                ],
                temperature=temperature,
                max_tokens=500
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"Error: {str(e)}"
    
    def categorize_email(self, categorization_prompt, email):
        """Categorize an email using the categorization prompt"""
        email_text = f"From: {email['sender']}\nSubject: {email['subject']}\n\n{email['body']}"
        return self.generate_completion(categorization_prompt, email_text, temperature=0.3)
    
    def extract_action_items(self, action_prompt, email):
        """Extract action items from an email"""
        email_text = f"From: {email['sender']}\nSubject: {email['subject']}\n\n{email['body']}"
        response = self.generate_completion(action_prompt, email_text, temperature=0.3)
        
        # Try to parse JSON response
        try:
            return json.loads(response)
        except:
            return {"tasks": []}
    
    def generate_reply(self, reply_prompt, email):
        """Generate a reply draft for an email"""
        email_text = f"From: {email['sender']}\nSubject: {email['subject']}\n\n{email['body']}"
        return self.generate_completion(reply_prompt, email_text, temperature=0.7)
    
    def chat_query(self, query, email_context, prompts):
        """
        Handle chat queries about emails
        
        Args:
            query: User's question
            email_context: Email content for context
            prompts: Available prompts for reference
        """
        system_prompt = f"""You are an email assistant. Help the user with their email-related queries.
        
Available context:
- Email content provided by user
- Categorization rules: {prompts.get('categorization', '')}
- Action item extraction rules: {prompts.get('action_item', '')}

Be concise and helpful."""
        
        return self.generate_completion(system_prompt, f"Email:\n{email_context}\n\nUser query: {query}", temperature=0.7)
