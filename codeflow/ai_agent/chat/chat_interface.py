"""
Chat Interface for AI Agent
Interactive Q&A about code
"""

import tkinter as tk
from tkinter import ttk
from typing import Dict, List, Optional, Any
from .intent_classifier import IntentClassifier


class ChatInterface(ttk.Frame):
    """
    Interactive chat interface for asking questions about code
    """
    
    def __init__(self, parent):
        super().__init__(parent)
        self.configure(style="TFrame")
        
        self.intent_classifier = IntentClassifier()
        self.knowledge_base = self._init_knowledge_base()
        self.main_window = None
        
        self._create_ui()
    
    def _create_ui(self):
        """Create chat UI"""
        # Chat history display
        self.chat_display = tk.Text(
            self,
            bg="#1e1e1e",
            fg="#d4d4d4",
            font=("Consolas", 10),
            wrap=tk.WORD,
            padx=10,
            pady=10,
            state=tk.DISABLED
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Input frame
        input_frame = ttk.Frame(self)
        input_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.input_entry = ttk.Entry(
            input_frame,
            font=("Consolas", 10)
        )
        self.input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self.input_entry.bind("<Return>", self._on_send)
        
        ttk.Button(
            input_frame,
            text="Send",
            command=self._on_send
        ).pack(side=tk.RIGHT)
        
        # Add welcome message
        self._add_message("AI", "Hello! I'm your CodeFlow AI Assistant. Ask me anything about your code!\n\nTry asking:\n- What does line 2 do?\n- Show me the variables\n- Explain the loop\n- What is a token?")
    
    def set_main_window(self, main_window):
        """Set reference to main window"""
        self.main_window = main_window
    
    def _on_send(self, event=None):
        """Handle send button click"""
        question = self.input_entry.get().strip()
        if not question:
            return
        
        # Add user message
        self._add_message("You", question)
        self.input_entry.delete(0, tk.END)
        
        # Process question
        self._process_question(question)
    
    def _add_message(self, sender: str, message: str):
        """Add message to chat display"""
        self.chat_display.configure(state=tk.NORMAL)
        
        # Add sender label
        self.chat_display.insert(tk.END, f"{sender}: ", "sender")
        
        # Add message
        self.chat_display.insert(tk.END, f"{message}\n\n")
        
        # Scroll to bottom
        self.chat_display.see(tk.END)
        
        self.chat_display.configure(state=tk.DISABLED)
    
    def _process_question(self, question: str):
        """Process user question and generate response"""
        # Classify intent
        result = self.intent_classifier.classify(question)
        intent = result['intent']
        entities = result['entities']
        
        # Generate response based on intent
        response = self._generate_response(intent, entities, question)
        
        # Add AI response
        self._add_message("AI", response)
    
    def _generate_response(self, intent: str, entities: Dict, question: str) -> str:
        """Generate response based on intent"""
        
        if intent == 'explain_line':
            return self._explain_line(entities)
        elif intent == 'show_variables':
            return self._show_variables()
        elif intent == 'explain_concept':
            return self._explain_concept(question)
        elif intent == 'show_binary':
            return self._show_binary(entities)
        elif intent == 'show_memory':
            return self._show_memory()
        elif intent == 'explain_loop':
            return self._explain_loop()
        elif intent == 'explain_condition':
            return self._explain_condition()
        else:
            return "I'm not sure I understand. Try asking about:\n- Specific lines (e.g., 'What does line 3 do?')\n- Variables (e.g., 'Show me the variables')\n- Concepts (e.g., 'What is a token?')\n- Control flow (e.g., 'Explain the loop')"
    
    def _explain_line(self, entities: Dict) -> str:
        """Explain what a specific line does"""
        if 'line_numbers' not in entities:
            return "Which line would you like me to explain? Please specify a line number."
        
        line_num = entities['line_numbers'][0]
        
        # Get line from source code
        if self.main_window and hasattr(self.main_window, 'editor'):
            editor = self.main_window.editor
            lines = editor.get(1.0, tk.END).split('\n')
            
            if line_num <= len(lines):
                line_code = lines[line_num - 1].strip()
                return f"Line {line_num}: `{line_code}`\n\nThis line is part of your program's execution. It will be processed during compilation and executed at runtime."
        
        return f"Line {line_num} not found in current code."
    
    def _show_variables(self) -> str:
        """Show current variables"""
        if self.main_window and hasattr(self.main_window, 'ai_agent_panel'):
            if self.main_window.ai_agent_panel.ai_agent:
                trace = self.main_window.ai_agent_panel.ai_agent.get_step_by_step()
                if trace:
                    variables = trace[-1].get('variables', {})
                    if variables:
                        msg = "Current Variables:\n\n"
                        for name, info in variables.items():
                            if isinstance(info, dict):
                                msg += f"  {name}: {info.get('value', '?')} ({info.get('type', 'int')})\n"
                            else:
                                msg += f"  {name}: {info}\n"
                        return msg
        
        return "No variables found. Run AI Agent analysis first."
    
    def _explain_concept(self, question: str) -> str:
        """Explain a compiler concept"""
        question_lower = question.lower()
        
        if 'token' in question_lower:
            return """A Token is the smallest unit of meaning in your code.

Example: `let x: int = 10;`

Tokens:
- [LET] - keyword for variable declaration
- [IDENT:x] - variable name
- [COLON] - type separator
- [INT] - type
- [EQUAL] - assignment operator
- [NUMBER:10] - value
- [SEMICOLON] - statement end

The Lexer breaks your code into tokens before parsing."""
        
        elif 'ast' in question_lower or 'syntax tree' in question_lower:
            return """AST (Abstract Syntax Tree) is a tree representation of your code's structure.

Example: `let x: int = 10;`

AST:
ProgramNode
└─ FunctionNode(main)
   └─ BlockNode
      └─ VarDeclNode
         ├─ name: x
         ├─ type: int
         └─ value: 10

The Parser builds the AST from tokens."""
        
        elif 'lexer' in question_lower or 'lexical' in question_lower:
            return """The Lexer (Lexical Analyzer) is the first stage of compilation.

It reads your source code character by character and groups them into tokens.

Process:
1. Read characters
2. Match patterns (keywords, identifiers, numbers)
3. Output token stream

Example: `if (x > 5)` → [IF] [LPAREN] [IDENT:x] [GREATER] [NUMBER:5] [RPAREN]"""
        
        elif 'parser' in question_lower:
            return """The Parser is the second stage of compilation.

It takes tokens from the Lexer and builds an Abstract Syntax Tree (AST).

Process:
1. Read token stream
2. Match grammar rules
3. Build tree structure
4. Report syntax errors

The AST represents the hierarchical structure of your code."""
        
        else:
            return "I can explain: tokens, AST, lexer, parser, semantic analysis, code generation. Ask me about any of these!"
    
    def _show_binary(self, entities: Dict) -> str:
        """Show binary conversion"""
        return "Binary visualization is available in the Binary tab of AI Agent panel. Click on the Binary tab to see decimal to binary conversions for all numbers in your code."
    
    def _show_memory(self) -> str:
        """Show memory layout"""
        return "Memory layout is available in the Memory tab of AI Agent panel. It shows variable addresses, types, and values in a simulated stack frame."
    
    def _explain_loop(self) -> str:
        """Explain loop execution"""
        return """Loops (while/for) repeat code while a condition is true.

Execution Flow:
1. Check condition
2. If TRUE: execute body
3. Update (for loop)
4. Go back to step 1
5. If FALSE: exit loop

The animation panel shows each iteration step-by-step!"""
    
    def _explain_condition(self) -> str:
        """Explain condition/branching"""
        return """Conditions (if/else) create branches in your code.

Execution Flow:
1. Evaluate condition (TRUE or FALSE)
2. If TRUE: execute 'if' branch
3. If FALSE: execute 'else' branch (if exists)

The flow chart shows both branches with TRUE/FALSE labels!"""
    
    def _init_knowledge_base(self) -> Dict:
        """Initialize knowledge base of compiler concepts"""
        return {
            'token': 'A token is the smallest unit of meaning...',
            'ast': 'AST stands for Abstract Syntax Tree...',
            'lexer': 'The Lexer performs lexical analysis...',
            'parser': 'The Parser builds the AST from tokens...',
            # More concepts can be added
        }