"""
Variable State Tracker — Dark Theme
"""

import tkinter as tk
from tkinter import ttk

class VariableTracker(ttk.Frame):
    """Variable tracker with dark theme"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.configure(style="TFrame")
        
        # Header
        header_frame = ttk.Frame(self)
        header_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(
            header_frame,
            text="VARIABLE TRACKER",
            style="Header.TLabel"
        ).pack(side=tk.LEFT)
        
        self.scope_label = ttk.Label(
            header_frame,
            text="Scope: global",
            style="TLabel"
        )
        self.scope_label.pack(side=tk.RIGHT)
        
        # Variable table with dark theme
        columns = ("name", "type", "value", "scope", "status")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=6)
        
        self.tree.heading("name", text="Name")
        self.tree.heading("type", text="Type")
        self.tree.heading("value", text="Value")
        self.tree.heading("scope", text="Scope")
        self.tree.heading("status", text="Status")
        
        self.tree.column("name", width=80)
        self.tree.column("type", width=60)
        self.tree.column("value", width=100)
        self.tree.column("scope", width=60)
        self.tree.column("status", width=60)
        
        self.tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.variables = {}
        self.item_ids = {}
    
    def update_variable(self, name, var_type, value, scope="local", status="active"):
        """Update or add variable"""
        self.variables[name] = {
            'type': var_type,
            'value': value,
            'scope': scope,
            'status': status
        }
        
        if name in self.item_ids:
            item_id = self.item_ids[name]
            self.tree.item(item_id, values=(name, var_type, str(value), scope, status))
        else:
            item_id = self.tree.insert("", "end", values=(name, var_type, str(value), scope, status))
            self.item_ids[name] = item_id
    
    def clear(self):
        """Clear all variables"""
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.variables.clear()
        self.item_ids.clear()


class ExecutionTrace(ttk.Frame):
    """Execution trace with dark theme"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.configure(style="TFrame")
        
        ttk.Label(
            self,
            text="EXECUTION TRACE",
            style="Header.TLabel"
        ).pack(anchor=tk.W, padx=5, pady=5)
        
        self.trace_list = tk.Listbox(
            self,
            bg="#1e1e1e",
            fg="#d4d4d4",
            font=("Consolas", 9),
            selectbackground="#264f78",
            selectforeground="white",
            highlightthickness=0
        )
        self.trace_list.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        scrollbar = ttk.Scrollbar(self, orient=tk.VERTICAL, command=self.trace_list.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.trace_list.configure(yscrollcommand=scrollbar.set)
        
        # Clear button
        ttk.Button(
            self,
            text="Clear",
            command=self.clear
        ).pack(pady=5)
    
    def add_trace(self, line_number, operation, details=""):
        """Add trace entry"""
        entry = f"Line {line_number}: {operation}"
        if details:
            entry += f" ({details})"
        self.trace_list.insert(tk.END, entry)
        self.trace_list.see(tk.END)
    
    def clear(self):
        """Clear all traces"""
        self.trace_list.delete(0, tk.END)