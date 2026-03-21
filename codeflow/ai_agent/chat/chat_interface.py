"""
Chat Interface for AI Agent
Interactive Q&A with knowledge base integration
"""

import tkinter as tk
from tkinter import ttk
from typing import Dict, List, Optional, Any
from datetime import datetime

from .intent_classifier import IntentClassifier
from .response_generator import ResponseGenerator
from .conversation_manager import ConversationManager
from ..knowledge_base.compiler_concepts import CompilerKnowledge
from ..knowledge_base.dsa_concepts import DSAKnowledge
from ..knowledge_base.memory_concepts import MemoryKnowledge
from ..knowledge_base.binary_concepts import BinaryKnowledge
from ..knowledge_base.coa_concepts import COAKnowledge
from ..knowledge_base.os_concepts import OSKnowledge


class ChatInterface(ttk.Frame):
    """
    Interactive chat interface for asking questions about code
    Integrated with knowledge base for accurate explanations
    """
    
    def __init__(self, parent):
        super().__init__(parent)
        self.configure(style="TFrame")
        
        self.main_window = None
        
        # Initialize components
        self.intent_classifier = IntentClassifier()
        self.response_generator = None  # Will init after knowledge base
        self.conversation_manager = ConversationManager()
        
        # Initialize knowledge bases
        self.compiler_kb = CompilerKnowledge()
        self.dsa_kb = DSAKnowledge()
        self.memory_kb = MemoryKnowledge()
        self.binary_kb = BinaryKnowledge()
        self.coa_kb = COAKnowledge()
        self.os_kb = OSKnowledge()
        
        # Initialize response generator with combined knowledge
        self._init_response_generator()
        
        self._create_ui()
    
    def _init_response_generator(self):
        """Initialize response generator with all knowledge bases"""
        # Combine all knowledge bases
        combined_kb = {}
        combined_kb.update(self.compiler_kb.CONCEPTS)
        combined_kb.update(self.dsa_kb.CONCEPTS)
        combined_kb.update(self.memory_kb.CONCEPTS)
        combined_kb.update(self.binary_kb.CONCEPTS)
        combined_kb.update(self.coa_kb.CONCEPTS)
        combined_kb.update(self.os_kb.CONCEPTS)
        
        self.response_generator = ResponseGenerator(knowledge_base=combined_kb)
    
    def _create_ui(self):
        """Create chat UI with visible input field"""
        # Main container with proper packing
        main_container = ttk.Frame(self)
        main_container.pack(fill=tk.BOTH, expand=True)
        
        # Chat header
        header_frame = ttk.Frame(main_container)
        header_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(
            header_frame,
            text="💬 AI CHAT ASSISTANT",
            style="Header.TLabel",
            font=("Segoe UI", 12, "bold")
        ).pack(side=tk.LEFT)
        
        ttk.Button(
            header_frame,
            text="🧹 Clear Chat",
            command=self._clear_chat,
            width=12
        ).pack(side=tk.RIGHT)
        
        # Chat history display (takes remaining space)
        self.chat_display = tk.Text(
            main_container,
            bg="#1e1e1e",
            fg="#d4d4d4",
            font=("Consolas", 10),
            wrap=tk.WORD,
            padx=10,
            pady=10
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Configure tags for styling
        self.chat_display.tag_configure("user", foreground="#007acc", font=("Consolas", 10, "bold"))
        self.chat_display.tag_configure("ai", foreground="#4ec9b0", font=("Consolas", 10, "bold"))
        self.chat_display.tag_configure("time", foreground="#858585", font=("Consolas", 8))
        self.chat_display.tag_configure("code", foreground="#ce9178", font=("Consolas", 9))
        self.chat_display.tag_configure("highlight", foreground="#ffff00", font=("Consolas", 10, "bold"))
        
        # Make chat display read-only
        self.chat_display.configure(state=tk.DISABLED)
        
        # Input frame (FIXED - always visible at bottom)
        input_frame = ttk.Frame(main_container)
        input_frame.pack(fill=tk.X, padx=10, pady=10, side=tk.BOTTOM)
        
        # Input entry (expandable)
        self.input_entry = ttk.Entry(
            input_frame,
            font=("Consolas", 10)
        )
        self.input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self.input_entry.bind("<Return>", self._on_send)
        
        # Send button
        ttk.Button(
            input_frame,
            text="Send",
            command=self._on_send,
            width=8
        ).pack(side=tk.RIGHT)
        
        # Suggested questions (scrollable frame)
        suggestion_container = ttk.Frame(main_container)
        suggestion_container.pack(fill=tk.X, padx=10, pady=5, side=tk.BOTTOM)
        
        ttk.Label(
            suggestion_container,
            text="💡 Suggested Questions:",
            style="TLabel",
            font=("Segoe UI", 9, "bold")
        ).pack(anchor=tk.W, pady=(0, 5))
        
        # Create scrollable frame for suggestions
        suggestions_frame = ttk.Frame(suggestion_container)
        suggestions_frame.pack(fill=tk.X)
        
        # Show first 6 suggestions
        suggestions = [
            "What does line 2 do?",
            "Explain the lexer",
            "Show me the variables",
            "What is binary?",
            "How does the while loop work?",
            "What is time complexity?"
        ]
        
        for i, question in enumerate(suggestions):
            btn = ttk.Button(
                suggestions_frame,
                text=question,
                command=lambda q=question: self._ask_suggestion(q),
                width=50
            )
            btn.pack(anchor=tk.W, pady=2)
        
        # Add welcome message
        self._add_message("ai", """Welcome to CodeFlow AI Assistant! 🤖

I can help you understand:
• Your code (line-by-line explanations)
• Compiler concepts (lexer, parser, AST, etc.)
• DSA concepts (sorting, searching, complexity)
• Memory & binary concepts
• Error explanations with fixes
• **The CodeFlow project itself!**

Try asking:
• "What does line 3 do?"
• "Explain the lexer"
• "Show me the variables"
• "How does CodeFlow compiler work?"
• "What is CodeFlow made of?"

Type your question below and press Enter!""")
    
    def set_main_window(self, main_window):
        """Set reference to main window"""
        self.main_window = main_window
    
    def _show_suggested_questions(self):
        """Show suggested questions"""
        suggestions = self.intent_classifier.get_suggested_questions()
        
        # Create clickable suggestion buttons
        suggestion_frame = ttk.Frame(self)
        suggestion_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(
            suggestion_frame,
            text="💡 Suggested Questions:",
            style="TLabel",
            font=("Segoe UI", 9, "bold")
        ).pack(anchor=tk.W)
        
        # Show first 6 suggestions
        for i, question in enumerate(suggestions[:6]):
            btn = ttk.Button(
                suggestion_frame,
                text=question,
                command=lambda q=question: self._ask_suggestion(q),
                width=50
            )
            btn.pack(anchor=tk.W, pady=2)
    
    def _ask_suggestion(self, question: str):
        """Handle suggested question click"""
        self.input_entry.delete(0, tk.END)
        self.input_entry.insert(0, question)
        self._on_send()
    
    def _on_send(self, event=None):
        """Handle send button click"""
        question = self.input_entry.get().strip()
        if not question:
            return
        
        # Add user message
        self._add_message("user", question)
        self.input_entry.delete(0, tk.END)
        
        # Add to conversation history
        self.conversation_manager.add_message("user", question)
        
        # Process question
        self._process_question(question)
    
    def _add_message(self, sender: str, message: str):
        """Add message to chat display"""
        self.chat_display.configure(state=tk.NORMAL)
        
        # Add timestamp
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.chat_display.insert(tk.END, f"[{timestamp}] ", "time")
        
        # Add sender label
        sender_label = "You" if sender == "user" else "AI"
        self.chat_display.insert(tk.END, f"{sender_label}: ", sender)
        
        # Add message with formatting
        self._insert_formatted_message(message)
        
        self.chat_display.insert(tk.END, "\n" + "─" * 80 + "\n\n")
        
        # Scroll to bottom
        self.chat_display.see(tk.END)
        self.chat_display.configure(state=tk.DISABLED)
    
    def _insert_formatted_message(self, message: str):
        """Insert message with code formatting"""
        # Simple code block detection
        lines = message.split('\n')
        in_code_block = False
        
        for line in lines:
            if '```' in line:
                in_code_block = not in_code_block
                continue
            
            if in_code_block:
                self.chat_display.insert(tk.END, line + "\n", "code")
            else:
                self.chat_display.insert(tk.END, line + "\n")
    
    def _process_question(self, question: str):
        """Process user question and generate response"""
        try:
            # Classify intent
            intent_result = self.intent_classifier.classify(question)
            intent = intent_result['intent']
            entities = intent_result['entities']
            confidence = intent_result['confidence']
            
            # Get context from main window
            context = self._get_context()
            context['question'] = question
            
            # Generate response
            response = self.response_generator.generate(intent, entities, context)
            
            # Add AI response
            self._add_message("ai", response)
            
            # Add to conversation history
            self.conversation_manager.add_message("ai", response)
            
            # Update topic
            self.conversation_manager.update_topic(intent)
            
        except Exception as e:
            error_msg = f"Sorry, I encountered an error: {str(e)}\n\nPlease try rephrasing your question."
            self._add_message("ai", error_msg)
    
    def _get_context(self) -> Dict:
        """Get context from main window (code, variables, etc.)"""
        context = {
            'source_code': '',
            'variables': {},
            'execution_trace': [],
            'errors': []
        }
        
        if self.main_window:
            # Get source code
            if hasattr(self.main_window, 'editor'):
                context['source_code'] = self.main_window.editor.get(1.0, tk.END)
            
            # Get variables from AI Agent panel
            if hasattr(self.main_window, 'ai_agent_panel') and self.main_window.ai_agent_panel:
                if self.main_window.ai_agent_panel.ai_agent:
                    trace = self.main_window.ai_agent_panel.ai_agent.get_step_by_step()
                    context['execution_trace'] = trace
                    if trace:
                        context['variables'] = trace[-1].get('variables', {})
            
            # Get errors
            if hasattr(self.main_window, 'notebook'):
                # Could extract from output tab
                pass
        
        return context
    
    def _clear_chat(self):
        """Clear chat history"""
        self.chat_display.configure(state=tk.NORMAL)
        self.chat_display.delete(1.0, tk.END)
        self.chat_display.configure(state=tk.DISABLED)
        self.conversation_manager.clear_history()
        
        # Re-show welcome message
        self._add_message("ai", "Chat cleared. How can I help you?")
        
        # Re-show suggestions
        for widget in self.winfo_children():
            if isinstance(widget, ttk.Frame):
                for child in widget.winfo_children():
                    if isinstance(child, ttk.Frame):
                        child.destroy()
        
        self._show_suggested_questions()
    
    def export_chat(self) -> str:
        """Export chat conversation"""
        return self.conversation_manager.export_conversation()
    
    def get_last_question(self) -> str:
        """Get last user question"""
        last_msg = self.conversation_manager.get_last_user_message()
        return last_msg.content if last_msg else ""