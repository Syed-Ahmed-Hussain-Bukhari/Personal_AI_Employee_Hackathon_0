# config/gemini_client.py
import google.generativeai as genai
from config.settings import settings
import logging

logger = logging.getLogger(__name__)

class GeminiClient:
    def __init__(self):
        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.model = genai.GenerativeModel('gemini-pro')
        
    def generate_response(self, prompt: str, context: str = "") -> str:
        """
        Generate response using Gemini API
        
        Args:
            prompt: The main task/question
            context: Additional context (e.g., file contents)
        
        Returns:
            Generated response text
        """
        try:
            full_prompt = f"""You are an AI Employee assistant. 

Context:
{context}

Task:
{prompt}

Please provide a clear, actionable response."""

            response = self.model.generate_content(full_prompt)
            return response.text
            
        except Exception as e:
            logger.error(f"Gemini API error: {e}")
            return f"Error generating response: {str(e)}"
    
    def analyze_email(self, email_content: str) -> dict:
        """Analyze email and suggest actions"""
        prompt = f"""Analyze this email and provide:
1. Priority level (high/medium/low)
2. Suggested actions (list)
3. Whether approval is needed (yes/no)

Email:
{email_content}

Respond in this exact format:
PRIORITY: [level]
ACTIONS:
- [action 1]
- [action 2]
APPROVAL_NEEDED: [yes/no]
"""
        response = self.generate_response(prompt)
        return self._parse_email_analysis(response)
    
    def _parse_email_analysis(self, response: str) -> dict:
        """Parse the structured response"""
        result = {
            'priority': 'medium',
            'actions': [],
            'approval_needed': True
        }
        
        lines = response.split('\n')
        current_section = None
        
        for line in lines:
            line = line.strip()
            if line.startswith('PRIORITY:'):
                result['priority'] = line.split(':', 1)[1].strip().lower()
            elif line.startswith('ACTIONS:'):
                current_section = 'actions'
            elif line.startswith('APPROVAL_NEEDED:'):
                result['approval_needed'] = 'yes' in line.lower()
            elif current_section == 'actions' and line.startswith('-'):
                result['actions'].append(line[1:].strip())
        
        return result

gemini_client = GeminiClient()