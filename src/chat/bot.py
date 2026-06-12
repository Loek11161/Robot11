"""Chat bot module using OpenAI."""

import sys
from pathlib import Path
from openai import OpenAI

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from config import (
    OPENAI_API_KEY,
    CHAT_MODEL,
    CHAT_TEMPERATURE,
    MAX_CHAT_HISTORY,
    ROBOT_NAME,
    ROBOT_PERSONALITY
)


def safe_print(text):
    """Print text, removing emojis if needed."""
    try:
        print(text)
    except UnicodeEncodeError:
        # Remove non-ASCII characters
        ascii_text = text.encode('ascii', 'ignore').decode('ascii')
        print(ascii_text)


class RobotChatBot:
    """AI chatbot for robot conversations."""
    
    def __init__(self):
        """Initialize chatbot."""
        self.client = OpenAI(api_key=OPENAI_API_KEY)
        self.conversation_history = []
        
        # Add system message with robot personality
        self.conversation_history.append({
            "role": "system",
            "content": ROBOT_PERSONALITY
        })
        
    def chat(self, user_input: str) -> str:
        """
        Process user input and generate response.
        
        Args:
            user_input: Text from user
            
        Returns:
            Robot's response text
        """
        if not user_input:
            return ""
            
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_input
        })
        
        safe_print(f"[THINK] Thinking about: {user_input}")
        
        try:
            # Get response from OpenAI
            response = self.client.chat.completions.create(
                model=CHAT_MODEL,
                messages=self.conversation_history,
                temperature=CHAT_TEMPERATURE,
                max_tokens=150  # Keep responses concise
            )
            
            assistant_message = response.choices[0].message.content
            
            # Add assistant response to history
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })
            
            # Keep conversation history manageable
            if len(self.conversation_history) > MAX_CHAT_HISTORY:
                # Keep system message + recent messages
                self.conversation_history = [
                    self.conversation_history[0]  # System message
                ] + self.conversation_history[-(MAX_CHAT_HISTORY-1):]
            
            safe_print(f"[ROBOT] Response: {assistant_message}")
            return assistant_message
            
        except Exception as e:
            safe_print(f"[ERROR] Chat error: {e}")
            return "Sorry, ik had een probleempje met nadenken. Kun je dat herhalen?"
    
    def clear_history(self):
        """Clear conversation history (keep system message)."""
        self.conversation_history = [self.conversation_history[0]]
        safe_print("[CLEAR] Conversation history cleared")
