"""
Flow Chart Renderer
Generates static flow charts from AST
"""

import tkinter as tk
from typing import Dict, List, Any, Optional
from .retro_terminal import RetroTerminal


class FlowChartRenderer:
    """
    Renders flow charts from execution trace or AST
    """
    
    def __init__(self, canvas: RetroTerminal):
        self.canvas = canvas
        self.x_offset = 100
        self.y_offset = 100
        self.box_width = 150
        self.box_height = 60
        self.spacing = 50
    
    def render_from_trace(self, trace: List[Dict]):
        """Render flow chart from execution trace"""
        self.canvas.clear()
        
        y = self.y_offset
        
        # Draw START
        self._draw_start_node(self.x_offset, y)
        y += self.box_height + self.spacing
        
        # Draw each step
        for step in trace:
            operation = step.get('operation', '')
            details = step.get('details', {})
            
            if operation == 'VAR_DECL':
                self._draw_process_node(
                    self.x_offset, y,
                    f"let {details.get('variable', 'var')}"
                )
            elif operation == 'ASSIGN':
                self._draw_process_node(
                    self.x_offset, y,
                    f"{details.get('variable', 'var')} = {details.get('value', '?')}"
                )
            elif operation == 'CONDITION':
                self._draw_decision_node(
                    self.x_offset, y,
                    "if (?)"
                )
            elif operation == 'PRINT':
                self._draw_io_node(
                    self.x_offset, y,
                    "print()"
                )
            elif operation == 'LOOP':
                self._draw_decision_node(
                    self.x_offset, y,
                    "while/for"
                )
            elif operation == 'RETURN':
                self._draw_process_node(
                    self.x_offset, y,
                    "return"
                )
            
            y += self.box_height + self.spacing
        
        # Draw END
        self._draw_end_node(self.x_offset, y)
    
    def _draw_start_node(self, x: int, y: int):
        """Draw start node (oval)"""
        self.canvas.create_oval(
            x - 60, y - 25, x + 60, y + 25,
            outline=self.canvas.colors['info'],
            width=2
        )
        self.canvas.create_text(
            x, y,
            text="START",
            fill=self.canvas.colors['info'],
            font=self.canvas.font_bold
        )
    
    def _draw_end_node(self, x: int, y: int):
        """Draw end node (oval)"""
        self.canvas.create_oval(
            x - 60, y - 25, x + 60, y + 25,
            outline=self.canvas.colors['info'],
            width=2
        )
        self.canvas.create_text(
            x, y,
            text="END",
            fill=self.canvas.colors['info'],
            font=self.canvas.font_bold
        )
    
    def _draw_process_node(self, x: int, y: int, text: str):
        """Draw process node (rectangle)"""
        self.canvas.create_rectangle(
            x - 70, y - 25, x + 70, y + 25,
            outline=self.canvas.colors['highlight'],
            width=2
        )
        self.canvas.create_text(
            x, y,
            text=text,
            fill=self.canvas.colors['text'],
            font=self.canvas.font_main
        )
    
    def _draw_decision_node(self, x: int, y: int, text: str):
        """Draw decision node (diamond)"""
        points = [
            x, y - 30,
            x + 70, y,
            x, y + 30,
            x - 70, y
        ]
        self.canvas.create_polygon(
            points,
            outline=self.canvas.colors['warning'],
            width=2
        )
        self.canvas.create_text(
            x, y,
            text=text,
            fill=self.canvas.colors['text'],
            font=self.canvas.font_main
        )
    
    def _draw_io_node(self, x: int, y: int, text: str):
        """Draw I/O node (parallelogram)"""
        points = [
            x - 70, y - 25,
            x + 70, y - 25,
            x + 50, y + 25,
            x - 50, y + 25
        ]
        self.canvas.create_polygon(
            points,
            outline=self.canvas.colors['info'],
            width=2
        )
        self.canvas.create_text(
            x, y,
            text=text,
            fill=self.canvas.colors['text'],
            font=self.canvas.font_main
        )