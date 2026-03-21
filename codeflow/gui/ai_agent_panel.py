"""
AI Agent Panel for CodeFlow GUI
Integrated: Binary, Memory, Trace, Explanations, Chat
"""

import tkinter as tk
from tkinter import ttk
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ai_agent import AIVisualAgent
from ai_agent.chat.chat_interface import ChatInterface


class AIAgentPanel(ttk.Frame):
    """AI Agent visualization panel with integrated chat"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.configure(style="TFrame")
        
        self.ai_agent = None
        self.current_visualizations = None
        self.main_window = None
        
        self._create_ui()
    
    def _create_ui(self):
        """Create AI Agent UI with tabs"""
        # Header
        header_frame = ttk.Frame(self)
        header_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(
            header_frame,
            text="🤖 AI VISUAL AGENT",
            style="Header.TLabel",
            font=("Segoe UI", 14, "bold")
        ).pack(side=tk.LEFT)
        
        # Action buttons
        btn_frame = ttk.Frame(header_frame)
        btn_frame.pack(side=tk.RIGHT)
        
        ttk.Button(
            btn_frame,
            text="🔍 Analyze Code",
            command=self._analyze_code,
            width=12
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            btn_frame,
            text="🧹 Clear",
            command=self._clear,
            width=12
        ).pack(side=tk.LEFT, padx=5)
        
        # Notebook for different visualizations
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Binary Tab
        self.binary_tab = ttk.Frame(self.notebook)
        self.binary_text = tk.Text(
            self.binary_tab,
            bg="#1e1e1e",
            fg="#d4d4d4",
            font=("Consolas", 10),
            wrap=tk.WORD,
            padx=10,
            pady=10
        )
        binary_scroll = ttk.Scrollbar(self.binary_tab, orient=tk.VERTICAL, command=self.binary_text.yview)
        self.binary_text.configure(yscrollcommand=binary_scroll.set)
        self.binary_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        binary_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.notebook.add(self.binary_tab, text="🔢 Binary")
        
        # Memory Tab
        self.memory_tab = ttk.Frame(self.notebook)
        self.memory_text = tk.Text(
            self.memory_tab,
            bg="#1e1e1e",
            fg="#d4d4d4",
            font=("Consolas", 10),
            wrap=tk.WORD,
            padx=10,
            pady=10
        )
        memory_scroll = ttk.Scrollbar(self.memory_tab, orient=tk.VERTICAL, command=self.memory_text.yview)
        self.memory_text.configure(yscrollcommand=memory_scroll.set)
        self.memory_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        memory_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.notebook.add(self.memory_tab, text="💾 Memory")
        
        # Execution Trace Tab
        self.trace_tab = ttk.Frame(self.notebook)
        self.trace_text = tk.Text(
            self.trace_tab,
            bg="#1e1e1e",
            fg="#d4d4d4",
            font=("Consolas", 10),
            wrap=tk.WORD,
            padx=10,
            pady=10
        )
        trace_scroll = ttk.Scrollbar(self.trace_tab, orient=tk.VERTICAL, command=self.trace_text.yview)
        self.trace_text.configure(yscrollcommand=trace_scroll.set)
        self.trace_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        trace_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.notebook.add(self.trace_tab, text="📜 Execution Trace")
        
        # Explanations Tab
        self.explain_tab = ttk.Frame(self.notebook)
        self.explain_text = tk.Text(
            self.explain_tab,
            bg="#1e1e1e",
            fg="#d4d4d4",
            font=("Consolas", 10),
            wrap=tk.WORD,
            padx=10,
            pady=10
        )
        explain_scroll = ttk.Scrollbar(self.explain_tab, orient=tk.VERTICAL, command=self.explain_text.yview)
        self.explain_text.configure(yscrollcommand=explain_scroll.set)
        self.explain_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        explain_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.notebook.add(self.explain_tab, text="💡 Explanations")
        
        # Chat Tab (NEW - Integrated)
        self.chat_tab = ttk.Frame(self.notebook)
        self.chat_interface = ChatInterface(self.chat_tab)
        self.chat_interface.pack(fill=tk.BOTH, expand=True)
        self.notebook.add(self.chat_tab, text="💬 Chat")
        
        # Status label
        self.status_label = ttk.Label(
            self,
            text="Click 'Analyze Code' to generate visualizations",
            style="TLabel"
        )
        self.status_label.pack(fill=tk.X, padx=10, pady=5)
    
    def set_main_window(self, main_window):
        """Set reference to main window"""
        self.main_window = main_window
        if self.chat_interface:
            self.chat_interface.set_main_window(main_window)
    
    def _analyze_code(self):
        """Analyze current code with AI Agent"""
        try:
            if self.main_window is None:
                parent = self.master
                while parent is not None:
                    if hasattr(parent, 'compiler'):
                        self.main_window = parent
                        break
                    parent = parent.master
            
            if self.main_window and hasattr(self.main_window, 'compiler'):
                compiler = self.main_window.compiler
                editor = self.main_window.editor
                source_code = editor.get(1.0, tk.END)
                
                # Compile
                result = compiler.compile(source_code)
                
                if not result.success:
                    self.status_label.config(text=f"❌ Compilation failed: {result.errors[0]}")
                    return
                
                # Initialize AI Agent
                self.ai_agent = AIVisualAgent()
                
                # Analyze
                self.current_visualizations = self.ai_agent.analyze(result, source_code)
                
                # Display results
                self._display_results()
                
                # Update chat context
                if self.chat_interface:
                    self.chat_interface._get_context()
                
                self.status_label.config(text="✅ Analysis complete!")
            else:
                self.status_label.config(text="❌ Could not access compiler")
        
        except Exception as e:
            self.status_label.config(text=f"❌ Error: {str(e)}")
            import traceback
            traceback.print_exc()
    
    def _display_results(self):
        """Display AI Agent results in tabs"""
        if not self.current_visualizations:
            return
        
        # Binary Tab
        self.binary_text.delete(1.0, tk.END)
        if self.current_visualizations.get('binary', {}).get('success'):
            for conv in self.current_visualizations['binary'].get('conversions', []):
                self.binary_text.insert(tk.END, conv.get('visual', '') + "\n")
        else:
            self.binary_text.insert(tk.END, "No binary visualizations available")
        
        # Memory Tab
        self.memory_text.delete(1.0, tk.END)
        if self.current_visualizations.get('memory', {}).get('success'):
            memory_viz = self.current_visualizations['memory'].get('visual', '')
            self.memory_text.insert(tk.END, memory_viz)
        else:
            self.memory_text.insert(tk.END, "No memory visualizations available")
        
        # Execution Trace Tab
        self.trace_text.delete(1.0, tk.END)
        trace = self.current_visualizations.get('execution_trace', [])
        if trace:
            for step in trace:
                self.trace_text.insert(tk.END, f"Step {step['step']}: {step['operation']}\n")
                self.trace_text.insert(tk.END, f"  Details: {step['details']}\n")
                self.trace_text.insert(tk.END, f"  Variables: {len(step['variables'])} active\n\n")
        else:
            self.trace_text.insert(tk.END, "No execution trace available")
        
        # Explanations Tab
        self.explain_text.delete(1.0, tk.END)
        explanations = self.current_visualizations.get('explanations', {})
        if explanations.get('success'):
            self.explain_text.insert(tk.END, explanations.get('text', ''))
        else:
            self.explain_text.insert(tk.END, "No explanations available")
    
    def _clear(self):
        """Clear all tabs"""
        self.binary_text.delete(1.0, tk.END)
        self.memory_text.delete(1.0, tk.END)
        self.trace_text.delete(1.0, tk.END)
        self.explain_text.delete(1.0, tk.END)
        self.status_label.config(text="Cleared. Click 'Analyze Code' to generate visualizations")
        self.current_visualizations = None
        self.ai_agent = None
    
    def get_ai_agent(self):
        """Get AI Agent instance"""
        return self.ai_agent