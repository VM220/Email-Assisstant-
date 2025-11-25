"""
Email Service - Handles email storage and retrieval
"""
import json
import os
from datetime import datetime

class EmailService:
    def __init__(self, inbox_file='data/mock_inbox.json', drafts_file='data/drafts.json'):
        self.inbox_file = inbox_file
        self.drafts_file = drafts_file
        self._ensure_files_exist()
    
    def _ensure_files_exist(self):
        """Create data files if they don't exist"""
        for file in [self.inbox_file, self.drafts_file]:
            if not os.path.exists(file):
                os.makedirs(os.path.dirname(file), exist_ok=True)
                with open(file, 'w', encoding='utf-8') as f:
                    json.dump([], f)
    
    def load_inbox(self):
        """Load all emails from inbox"""
        try:
            with open(self.inbox_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading inbox: {e}")
            return []
    
    def save_inbox(self, emails):
        """Save emails to inbox"""
        try:
            with open(self.inbox_file, 'w', encoding='utf-8') as f:
                json.dump(emails, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving inbox: {e}")
            return False
    
    def get_email(self, email_id):
        """Get a specific email by ID"""
        emails = self.load_inbox()
        for email in emails:
            if email['id'] == email_id:
                return email
        return None
    
    def update_email(self, email_id, updates):
        """Update email fields"""
        emails = self.load_inbox()
        for email in emails:
            if email['id'] == email_id:
                email.update(updates)
                break
        return self.save_inbox(emails)
    
    def load_drafts(self):
        """Load all drafts"""
        try:
            with open(self.drafts_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading drafts: {e}")
            return []
    
    def save_draft(self, draft):
        """Save a new draft"""
        drafts = self.load_drafts()
        draft['id'] = len(drafts) + 1
        draft['created_at'] = datetime.now().isoformat()
        drafts.append(draft)
        
        try:
            with open(self.drafts_file, 'w', encoding='utf-8') as f:
                json.dump(drafts, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving draft: {e}")
            return False
    
    def get_emails_by_category(self, category):
        """Filter emails by category"""
        emails = self.load_inbox()
        return [e for e in emails if e.get('category') == category]
