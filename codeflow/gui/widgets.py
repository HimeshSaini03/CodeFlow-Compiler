import tkinter as tk
from tkinter import ttk

class StyledButton(tk.Button):
    """Modern styled button"""
    def __init__(self, parent, text, command=None, width=10, color="#007acc"):
        super().__init__(
            parent, 
            text=text, 
            command=command, 
            width=width,
            bg=color,
            fg="white",
            font=("Segoe UI", 10, "bold"),
            border=0,
            padx=15,
            pady=5,
            cursor="hand2",
            activebackground=self._lighten_color(color),
            activeforeground="white"
        )
    
    def _lighten_color(self, color):
        """Lighten color for hover state"""
        # Simple color lightening (for hex colors)
        if color.startswith("#") and len(color) == 7:
            r = int(color[1:3], 16)
            g = int(color[3:5], 16)
            b = int(color[5:7], 16)
            r = min(255, r + 30)
            g = min(255, g + 30)
            b = min(255, b + 30)
            return f"#{r:02x}{g:02x}{b:02x}"
        return color

class PanelFrame(ttk.LabelFrame):
    """Styled panel frame"""
    def __init__(self, parent, text):
        super().__init__(parent, text=text, padding=10)
        self.configure(relief=tk.RAISED, borderwidth=1)

class ReadOnlyText(tk.Text):
    """Read-only text widget for output"""
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self.configure(
            state=tk.DISABLED, 
            wrap=tk.WORD, 
            font=("Consolas", 10),
            padx=10,
            pady=10
        )
    
    def write(self, text):
        """Write text to widget"""
        self.configure(state=tk.NORMAL)
        self.insert(tk.END, text)
        self.configure(state=tk.DISABLED)
    
    def clear(self):
        """Clear all text"""
        self.configure(state=tk.NORMAL)
        self.delete(1.0, tk.END)
        self.configure(state=tk.DISABLED)
    
    def append(self, text):
        """Append text to widget"""
        self.configure(state=tk.NORMAL)
        self.insert(tk.END, text + "\n")
        self.configure(state=tk.DISABLED)