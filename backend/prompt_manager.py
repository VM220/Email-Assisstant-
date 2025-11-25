"""
Prompt Manager - Handles storage and retrieval of prompt templates
"""
import json
import os

class PromptManager:
    def __init__(self, prompts_file='data/prompts.json'):
        self.prompts_file = prompts_file
        self._ensure_file_exists()
    
    def _ensure_file_exists(self):
        """Create prompts file with defaults if it doesn't exist"""
        if not os.path.exists(self.prompts_file):
            os.makedirs(os.path.dirname(self.prompts_file), exist_ok=True)
            default_prompts = {
                "categorization": "Categorize this email into: Important, Newsletter, Spam, To-Do",
                "action_item": "Extract tasks from the email in JSON format",
                "auto_reply": "Generate a professional reply"
            }
            self.save_prompts(default_prompts)
    
    def load_prompts(self):
        """Load all prompts from storage"""
        try:
            with open(self.prompts_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading prompts: {e}")
            return {}
    
    def save_prompts(self, prompts):
        """Save prompts to storage"""
        try:
            with open(self.prompts_file, 'w', encoding='utf-8') as f:
                json.dump(prompts, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving prompts: {e}")
            return False
    
    def get_prompt(self, prompt_type):
        """Get a specific prompt by type"""
        prompts = self.load_prompts()
        return prompts.get(prompt_type, "")
    
    def update_prompt(self, prompt_type, content):
        """Update a specific prompt"""
        prompts = self.load_prompts()
        prompts[prompt_type] = content
        return self.save_prompts(prompts)
