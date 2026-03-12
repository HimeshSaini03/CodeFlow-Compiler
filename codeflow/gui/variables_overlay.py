"""
Variables View Overlay — Full Screen
"""

import tkinter as tk
from tkinter import ttk

class VariablesOverlay(tk.Toplevel):
    """Full-screen variables visualization overlay"""
    
    def __init__(self, parent, compiler):
        super().__init__(parent)
        self.title("Variables View — CodeFlow")
        self.geometry("1400x900")
        self.configure(bg="#1e1e1e")
        
        self.compiler = compiler
        self.last_result = None
        
        self.transient(parent)
        
        self._create_header()
        self._create_content()
    
    def _create_header(self):
        """Create header with back button"""
        header = ttk.Frame(self)
        header.pack(fill=tk.X, padx=20, pady=15)
        
        tk.Button(
            header,
            text="← Back to Home",
            command=self.hide,
            bg="#007acc",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            border=0,
            padx=20,
            pady=8,
            cursor="hand2"
        ).pack(side=tk.LEFT)
        
        ttk.Label(
            header,
            text="📋 VARIABLE TRACKER",
            style="Header.TLabel",
            font=("Segoe UI", 14, "bold")
        ).pack(side=tk.LEFT, padx=20)
        
        self.status_label = tk.Label(
            header,
            text="● Compile code to see variables",
            bg="#1e1e1e",
            fg="#858585",
            font=("Segoe UI", 11)
        )
        self.status_label.pack(side=tk.RIGHT)
    
    def _create_content(self):
        """Create variables content"""
        content = ttk.Frame(self)
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Variable table
        columns = ("name", "type", "value", "scope", "status")
        self.tree = ttk.Treeview(content, columns=columns, show="headings", height=20)
        
        self.tree.heading("name", text="Variable Name")
        self.tree.heading("type", text="Type")
        self.tree.heading("value", text="Value")
        self.tree.heading("scope", text="Scope")
        self.tree.heading("status", text="Status")
        
        self.tree.column("name", width=150)
        self.tree.column("type", width=100)
        self.tree.column("value", width=150)
        self.tree.column("scope", width=100)
        self.tree.column("status", width=100)
        
        self.tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Info panel
        info = ttk.LabelFrame(content, text="About Variables", padding=15)
        info.pack(fill=tk.X, padx=5, pady=10)
        
        info_text = """
        Variables are tracked during compilation:
        - Name: Variable identifier
        - Type: Data type (int, bool, string, array)
        - Value: Initial or current value
        - Scope: Where variable is accessible (global, local)
        - Status: Active, Modified, or Out of Scope
        """
        ttk.Label(
            info,
            text=info_text,
            style="TLabel",
            justify=tk.LEFT
        ).pack(anchor=tk.W)
    
    def update_result(self, result):
        """Update with compilation result"""
        self.last_result = result
        self.tree.delete(*self.tree.get_children())
        
        if result.success and result.ast:
            self.status_label.config(text="● Variables found", fg="#4ec9b0")
            self._extract_variables(result.ast)
        else:
            self.status_label.config(text="● No variables", fg="#f44747")
    
    def _extract_variables(self, ast):
        """Extract variables from AST"""
        from compiler.ast_nodes import VarDeclNode, FunctionNode
        
        for func in ast.functions:
            # Add parameters
            for param in func.params:
                self.tree.insert("", "end", values=(
                    param.name,
                    param.type,
                    "(parameter)",
                    "local",
                    "active"
                ))
            
            # Add local variables
            if func.body:
                self._extract_from_block(func.body, "local")
    
    def _extract_from_block(self, block, scope):
        """Extract variables from block"""
        from compiler.ast_nodes import VarDeclNode
        
        for stmt in block.statements:
            if isinstance(stmt, VarDeclNode):
                value = stmt.value.value if stmt.value and hasattr(stmt.value, 'value') else "0"
                self.tree.insert("", "end", values=(
                    stmt.name,
                    stmt.type,
                    value,
                    scope,
                    "active"
                ))
    
    def show(self):
        """Show overlay"""
        self.deiconify()
        self.lift()
        self.focus_force()
    
    def hide(self):
        """Hide overlay"""
        self.withdraw()