"""
Email Processing Agent - Orchestrates email processing workflow
"""
from backend.email_service import EmailService
from backend.llm_service import LLMService
from backend.prompt_manager import PromptManager

class EmailAgent:
    def __init__(self):
        self.email_service = EmailService()
        self.llm_service = LLMService()
        self.prompt_manager = PromptManager()
    
    def process_email(self, email_id):
        """
        Process a single email: categorize and extract action items
        
        Returns:
            dict: Processing results
        """
        email = self.email_service.get_email(email_id)
        if not email:
            return {"error": "Email not found"}
        
        prompts = self.prompt_manager.load_prompts()
        
        # Categorize email
        category = self.llm_service.categorize_email(
            prompts.get('categorization', ''),
            email
        )
        
        # Extract action items
        action_items = self.llm_service.extract_action_items(
            prompts.get('action_item', ''),
            email
        )
        
        # Update email with results
        self.email_service.update_email(email_id, {
            'category': category,
            'action_items': action_items
        })
        
        return {
            'email_id': email_id,
            'category': category,
            'action_items': action_items
        }
    
    def process_all_emails(self):
        """Process all emails in the inbox"""
        emails = self.email_service.load_inbox()
        results = []
        
        for email in emails:
            result = self.process_email(email['id'])
            results.append(result)
        
        return results
    
    def generate_reply_draft(self, email_id):
        """Generate a reply draft for an email"""
        email = self.email_service.get_email(email_id)
        if not email:
            return {"error": "Email not found"}
        
        prompts = self.prompt_manager.load_prompts()
        reply_body = self.llm_service.generate_reply(
            prompts.get('auto_reply', ''),
            email
        )
        
        # Create draft
        draft = {
            'reply_to_id': email_id,
            'to': email['sender'],
            'subject': f"Re: {email['subject']}",
            'body': reply_body,
            'metadata': {
                'original_category': email.get('category'),
                'action_items': email.get('action_items')
            }
        }
        
        self.email_service.save_draft(draft)
        return draft
    
    def chat_with_email(self, email_id, query):
        """
        Interactive chat about a specific email
        
        Args:
            email_id: ID of the email to discuss
            query: User's question
        
        Returns:
            str: Agent's response
        """
        email = self.email_service.get_email(email_id)
        if not email:
            return "Email not found"
        
        email_context = f"From: {email['sender']}\nSubject: {email['subject']}\n\n{email['body']}"
        if email.get('category'):
            email_context += f"\n\nCategory: {email['category']}"
        if email.get('action_items'):
            email_context += f"\nAction Items: {email['action_items']}"
        
        prompts = self.prompt_manager.load_prompts()
        return self.llm_service.chat_query(query, email_context, prompts)
    
    def general_inbox_query(self, query):
        """
        Answer general questions about the inbox
        
        Args:
            query: User's question (e.g., "Show me all urgent emails")
        
        Returns:
            str: Agent's response
        """
        emails = self.email_service.load_inbox()
        
        # Build context from all emails
        inbox_summary = f"Total emails: {len(emails)}\n\n"
        for email in emails:
            inbox_summary += f"ID {email['id']}: {email['subject']} (From: {email['sender']}, Category: {email.get('category', 'Uncategorized')})\n"
        
        prompts = self.prompt_manager.load_prompts()
        return self.llm_service.chat_query(query, inbox_summary, prompts)
