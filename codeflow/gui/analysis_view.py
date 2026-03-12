"""
Analysis View — Output Tabs (Home Page)
"""

import tkinter as tk
from tkinter import ttk

class AnalysisView(ttk.Notebook):
    """Tabbed output view for home page"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.configure(padding=0)
        
        self.tabs = {}
        self._create_tabs()
    
    def _create_tabs(self):
        """Create output tabs"""
        tab_names = ["Output", "Tokens", "AST", "C Code"]
        
        for name in tab_names:
            frame = ttk.Frame(self)
            
            text = tk.Text(
                frame,
                bg="#1e1e1e",
                fg="#d4d4d4",
                font=("Consolas", 10),
                wrap=tk.WORD,
                padx=10,
                pady=10
            )
            text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
            
            scrollbar = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=text.yview)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
            text.configure(yscrollcommand=scrollbar.set)
            
            self.add(frame, text=name)
            self.tabs[name] = text
    
    def update_tab(self, name, content):
        """Update tab content"""
        if name in self.tabs:
            self.tabs[name].configure(state=tk.NORMAL)
            self.tabs[name].delete(1.0, tk.END)
            self.tabs[name].insert(tk.END, content)
            self.tabs[name].configure(state=tk.DISABLED)
    
    def clear_all(self):
        """Clear all tabs"""
        for text in self.tabs.values():
            text.configure(state=tk.NORMAL)
            text.delete(1.0, tk.END)
            text.configure(state=tk.DISABLED)