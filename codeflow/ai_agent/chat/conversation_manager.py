"""
Conversation Manager for AI Agent Chat
Manages conversation history and context
"""

from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Message:
    """Represents a chat message"""
    sender: str  # 'user' or 'ai'
    content: str
    timestamp: datetime = field(default_factory=datetime.now)
    metadata: Dict = field(default_factory=dict)


class ConversationManager:
    """
    Manages conversation history and context
    Maintains state across multiple interactions
    """
    
    def __init__(self, max_history: int = 50):
        self.max_history = max_history
        self.messages: List[Message] = []
        self.context: Dict[str, Any] = {}
        self.current_topic: Optional[str] = None
    
    def add_message(self, sender: str, content: str, metadata: Dict = None):
        """Add a message to conversation history"""
        message = Message(
            sender=sender,
            content=content,
            metadata=metadata or {}
        )
        
        self.messages.append(message)
        
        # Trim history if too long
        if len(self.messages) > self.max_history:
            self.messages = self.messages[-self.max_history:]
    
    def get_history(self, limit: int = None) -> List[Message]:
        """Get conversation history"""
        if limit:
            return self.messages[-limit:]
        return self.messages.copy()
    
    def clear_history(self):
        """Clear conversation history"""
        self.messages = []
        self.context = {}
        self.current_topic = None
    
    def set_context(self, key: str, value: Any):
        """Set context value"""
        self.context[key] = value
    
    def get_context(self, key: str, default: Any = None) -> Any:
        """Get context value"""
        return self.context.get(key, default)
    
    def update_topic(self, topic: str):
        """Update current conversation topic"""
        self.current_topic = topic
    
    def get_related_messages(self, topic: str) -> List[Message]:
        """Get messages related to a topic"""
        related = []
        for msg in self.messages:
            if topic.lower() in msg.content.lower():
                related.append(msg)
        return related
    
    def get_last_user_message(self) -> Optional[Message]:
        """Get last user message"""
        for msg in reversed(self.messages):
            if msg.sender == 'user':
                return msg
        return None
    
    def get_last_ai_message(self) -> Optional[Message]:
        """Get last AI message"""
        for msg in reversed(self.messages):
            if msg.sender == 'ai':
                return msg
        return None
    
    def export_conversation(self) -> str:
        """Export conversation as text"""
        lines = []
        lines.append("=" * 60)
        lines.append("CODEFLOW AI AGENT - CONVERSATION LOG")
        lines.append(f"Started: {self.messages[0].timestamp if self.messages else 'N/A'}")
        lines.append("=" * 60)
        lines.append("")
        
        for msg in self.messages:
            prefix = "You" if msg.sender == 'user' else "AI"
            lines.append(f"[{msg.timestamp.strftime('%H:%M:%S')}] {prefix}:")
            lines.append(msg.content)
            lines.append("")
        
        return "\n".join(lines)
    
    def summarize_conversation(self) -> str:
        """Summarize conversation topics"""
        if not self.messages:
            return "No conversation yet"
        
        topics = set()
        for msg in self.messages:
            # Extract potential topics
            words = msg.content.lower().split()
            for word in words:
                if len(word) > 4:  # Skip short words
                    topics.add(word)
        
        return f"Conversation covered: {', '.join(list(topics)[:10])}"