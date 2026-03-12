"""
Pipeline View Overlay — Full Screen
"""

import tkinter as tk
from tkinter import ttk

class PipelineOverlay(tk.Toplevel):
    """Full-screen pipeline visualization overlay"""
    
    def __init__(self, parent, compiler):
        super().__init__(parent)
        self.title("Pipeline View — CodeFlow")
        self.geometry("1400x900")
        self.configure(bg="#1e1e1e")
        
        self.compiler = compiler
        self.last_result = None
        
        # Make modal-like (stay on top)
        self.transient(parent)
        
        # Create UI
        self._create_header()
        self._create_content()
    
    def _create_header(self):
        """Create header with back button"""
        header = ttk.Frame(self)
        header.pack(fill=tk.X, padx=20, pady=15)
        
        # Back button (LEFT)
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
        
        # Title (CENTER)
        ttk.Label(
            header,
            text="📊 COMPILATION PIPELINE",
            style="Header.TLabel",
            font=("Segoe UI", 14, "bold")
        ).pack(side=tk.LEFT, padx=20)
        
        # Status (RIGHT)
        self.status_label = tk.Label(
            header,
            text="● Ready",
            bg="#1e1e1e",
            fg="#858585",
            font=("Segoe UI", 11)
        )
        self.status_label.pack(side=tk.RIGHT)
    
    def _create_content(self):
        """Create pipeline visualization content"""
        content = ttk.Frame(self)
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Pipeline canvas
        self.canvas = tk.Canvas(
            content,
            bg="#1e1e1e",
            highlightthickness=0
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # Draw pipeline stages
        self._draw_pipeline()
        
        # Info panel
        info = ttk.LabelFrame(content, text="How It Works", padding=15)
        info.pack(fill=tk.X, padx=5, pady=10)
        
        info_text = """
        1. Source → Your CodeFlow code (.cf file)
        2. Lexer → Breaks code into tokens (keywords, identifiers, operators)
        3. Parser → Builds Abstract Syntax Tree (AST) from tokens
        4. Semantic → Type checking, variable validation, scope resolution
        5. CodeGen → Translates AST to C code
        6. GCC → Compiles C code to executable
        7. Execute → Runs the final program
        """
        ttk.Label(
            info,
            text=info_text,
            style="TLabel",
            justify=tk.LEFT
        ).pack(anchor=tk.W)
    
    def _draw_pipeline(self):
        """Draw pipeline stages"""
        self.canvas.delete("all")
        
        stages = [
            ("Source", "Your .cf code", "#007acc"),
            ("Lexer", "Tokenize input", "#007acc"),
            ("Parser", "Build AST", "#007acc"),
            ("Semantic", "Type check", "#007acc"),
            ("CodeGen", "Generate C", "#007acc"),
            ("GCC", "Compile C", "#007acc"),
            ("Execute", "Run program", "#007acc")
        ]
        
        canvas_width = 1200
        canvas_height = 400
        num_stages = len(stages)
        stage_width = canvas_width // num_stages
        center_y = canvas_height // 2
        
        self.stage_items = []
        
        for i, (name, desc, color) in enumerate(stages):
            x = stage_width * i + stage_width // 2
            
            # Box
            box = self.canvas.create_rectangle(
                x - 70, center_y - 50, x + 70, center_y + 50,
                fill="#2d2d2d", outline=color, width=3
            )
            
            # Name
            name_text = self.canvas.create_text(
                x, center_y - 15, text=name, fill="#d4d4d4",
                font=("Segoe UI", 11, "bold")
            )
            
            # Description
            desc_text = self.canvas.create_text(
                x, center_y + 20, text=desc, fill="#858585",
                font=("Segoe UI", 9)
            )
            
            # Arrow
            if i < num_stages - 1:
                self.canvas.create_line(
                    x + 70, center_y, x + stage_width - 70, center_y,
                    fill="#007acc", width=3, arrow=tk.LAST
                )
            
            self.stage_items.append({
                "box": box,
                "name": name_text,
                "desc": desc_text,
                "original_color": color
            })
    
    def update_result(self, result):
        """Update visualization with compilation result"""
        self.last_result = result
        
        if result.success:
            self.status_label.config(text="● Success", fg="#4ec9b0")
            color = "#4ec9b0"
        else:
            self.status_label.config(text="● Failed", fg="#f44747")
            color = "#f44747"
        
        # Animate all stages
        for item in self.stage_items:
            self.canvas.itemconfig(item["box"], outline=color, width=4)
    
    def show(self):
        """Show overlay"""
        self.deiconify()
        self.lift()
        self.focus_force()
    
    def hide(self):
        """Hide overlay (return to home)"""
        self.withdraw()