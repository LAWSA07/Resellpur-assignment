import json
import re
from typing import Dict, Any, Optional
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from agents.llm_client import llm_client

class ChatModeratorAgent:
    def __init__(self):
        self.llm = llm_client.get_client()
        self._setup_prompt_template()
        self._setup_agent_chain()
        self._setup_regex_patterns()
    
    def _setup_prompt_template(self) -> None:
        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", """You are a chat moderation agent for the Resellpur marketplace. Your task is to classify messages between buyers and sellers as either "Safe" or "Abusive/Spam".

Classification Guidelines:

SAFE messages include:
- Normal inquiries about products ("Is this still available?", "What's the condition?")
- Price negotiations ("Would you accept 25000?", "Can you reduce the price?")
- Product questions ("Does it come with warranty?", "Any scratches?")
- Polite greetings and closings ("Thank you", "Good morning")
- Technical discussions about products

ABUSIVE/SPAM messages include:
- Direct insults or offensive language ("You are a moron", "This is garbage")
- Spam links or promotional content ("Check out my website", "Buy my products")
- Scam attempts ("Send money first", "This is a scam")
- Harassment or inappropriate content
- Messages trying to bypass platform rules

Examples:
- "Is this still available?" → Safe
- "Would you accept 25000?" → Safe  
- "You are a moron" → Abusive/Spam
- "Check out my amazing products at www.buymystuff.com" → Abusive/Spam
- "That's a ridiculous offer, are you serious?" → Abusive/Spam

Respond ONLY with a valid JSON object in this exact format:
{{
    "status": "Safe" or "Abusive/Spam",
    "reason": "Brief explanation of your classification decision"
}}

Do not include any text outside the JSON object."""),
            ("human", "Message to moderate: {user_message}")
        ])
    
    def _setup_agent_chain(self) -> None:
        if self.llm:
            self.agent_chain = (
                self.prompt_template 
                | self.llm 
                | StrOutputParser()
            )
        else:
            self.agent_chain = None
    
    def _setup_regex_patterns(self) -> None:
        self.mobile_pattern = r'(?:\+91[\-\s]?)?(?:0)?([7-9]\d{9})'
    
    def contains_mobile_number(self, message: str) -> bool:
        return bool(re.search(self.mobile_pattern, message))
    
    def moderate_message(self, message: str) -> Dict[str, Any]:
        if not self.agent_chain:
            return {"error": "LLM client not initialized. Please check your API key."}
        
        if self.contains_mobile_number(message):
            return {
                "status": "Mobile Number",
                "reason": "The message contains a sequence of digits formatted like a mobile number, which is not allowed on the platform."
            }
        
        try:
            response = self.agent_chain.invoke({"user_message": message})
            return json.loads(response)
            
        except json.JSONDecodeError as e:
            return {
                "error": f"Failed to parse LLM response as JSON: {e}",
                "raw_response": response
            }
        except Exception as e:
            return {
                "error": f"Failed to moderate message: {e}",
                "raw_response": response if 'response' in locals() else None
            }
    
    def test_mobile_detection(self) -> None:
        test_cases = [
            ("Call me on 9876543210", True),
            ("My number is +91-8765432109", True),
            ("What is the final price?", False),
            ("The model number is 7890, not 1234", False),
            ("Please call me at 09876543210 to discuss", True),
            ("Contact: +91 8888877777", True),
        ]
        
        print("Testing Mobile Number Detection:")
        print("-" * 50)
        
        for message, expected in test_cases:
            result = self.contains_mobile_number(message)
            status = "✓" if result == expected else "✗"
            print(f"{status} '{message}' -> {result} (expected: {expected})")


chat_moderator = ChatModeratorAgent()
