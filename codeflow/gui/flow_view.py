"""
Pipeline Visualization for CodeFlow.
Shows compilation stages with animations.
Now embeddable as a Frame (not Toplevel).
"""

import tkinter as tk
from tkinter import ttk
from typing import List, Dict

class FlowView(ttk.Frame):
    """
    Embedded pipeline visualization.
    Shows compilation stages horizontally.
    """
    
    def __init__(self, parent):
        super().__init__(parent)
        self.configure(style="TFrame")
        
        self.canvas = tk.Canvas(
            self,
            bg="#1e1e1e",
            highlightthickness=0,
            height=150
        )
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Stage information
        self.stages: List[dict] = []
        self.stage_names = [
            "Source",
            "Lexer",
            "Parser",
            "Semantic",
            "CodeGen",
            "GCC",
            "Execute"
        ]
        self.stage_descriptions = [
            "Source code (.cf)",
            "Tokenizes input",
            "Builds AST",
            "Type checking",
            "Generates C",
            "Compiles C",
            "Runs program"
        ]
        
        self._draw_pipeline()
    
    def _draw_pipeline(self):
        """Draw pipeline stages"""
        self.canvas.delete("all")
        self.stages.clear()
        
        canvas_width = 800
        canvas_height = 150
        num_stages = len(self.stage_names)
        stage_width = canvas_width // num_stages
        center_y = canvas_height // 2
        
        for i, (name, desc) in enumerate(zip(self.stage_names, self.stage_descriptions)):
            x = stage_width * i + stage_width // 2
            
            # Draw stage box
            box = self.canvas.create_rectangle(
                x - 50, center_y - 35, x + 50, center_y + 35,
                fill="#2d2d2d", outline="#007acc", width=2
            )
            
            # Draw stage name
            text = self.canvas.create_text(
                x, center_y - 10, text=name, fill="#d4d4d4",
                font=("Segoe UI", 9, "bold")
            )
            
            # Draw description
            desc_text = self.canvas.create_text(
                x, center_y + 15, text=desc, fill="#858585",
                font=("Segoe UI", 7)
            )
            
            # Draw connector arrow
            if i < num_stages - 1:
                self.canvas.create_line(
                    x + 50, center_y, x + stage_width - 50, center_y,
                    fill="#007acc", width=2, arrow=tk.LAST
                )
            
            self.stages.append({
                "box": box,
                "text": text,
                "desc": desc_text,
                "name": name,
                "index": i
            })
    
    def update_status(self, success: bool):
        """Update pipeline visualization based on result"""
        color = "#4ec9b0" if success else "#f44747"
        
        for stage in self.stages:
            self.canvas.itemconfig(stage["box"], outline=color, width=3)
            
            # Animate glow effect
            self._animate_glow(stage["box"], color)
    
    def _animate_glow(self, item_id: int, color: str, pulses: int = 2):
        """Animate glow effect on stage"""
        def pulse(count):
            if count <= 0:
                self.canvas.itemconfig(item_id, outline="#007acc", width=2)
                return
            
            # Toggle color
            current = self.canvas.itemcget(item_id, "outline")
            new_color = color if current != color else "#007acc"
            self.canvas.itemconfig(item_id, outline=new_color, width=3)
            
            # Schedule next pulse
            self.after(300, lambda: pulse(count - 1))
        
        pulse(pulses)
    
    def highlight_stage(self, stage_index: int):
        """Highlight a specific stage"""
        if 0 <= stage_index < len(self.stages):
            stage = self.stages[stage_index]
            self.canvas.itemconfig(stage["box"], outline="#f44747", width=4)
    
    def reset(self):
        """Reset all stages to default"""
        for stage in self.stages:
            self.canvas.itemconfig(stage["box"], outline="#007acc", width=2)
    
    def clear(self):
        """Clear visualization"""
        self.reset()