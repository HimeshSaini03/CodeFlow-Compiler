"""
Execution Animator
Clean, organized real-time code execution visualization
"""

import tkinter as tk
from typing import Dict, List, Any, Optional


class ExecutionAnimator:
    """
    Animates code execution step-by-step
    Clean layout with no overlapping
    """
    
    def __init__(self, code_canvas: tk.Canvas, flow_canvas: tk.Canvas, memory_canvas: tk.Canvas):
        self.code_canvas = code_canvas
        self.flow_canvas = flow_canvas
        self.memory_canvas = memory_canvas
        
        self.execution_trace = []
        self.current_step = 0
        self.animation_speed = 800
        self.is_animating = False
        self.animation_callback = None
        self.main_window = None
        
        # Layout constants (CLEAN, NO OVERLAP)
        self.code_x = 20
        self.code_y = 20
        self.line_height = 25
        self.flow_x = 150
        self.flow_y = 30
        self.box_width = 120
        self.box_height = 40
        self.box_spacing = 60
        
        # Colors
        self.colors = {
            'bg': '#0a0a0a',
            'text': '#00ff00',
            'text_dim': '#006600',
            'highlight': '#00ff00',
            'highlight_box': '#004400',
            'info': '#00ffff',
            'warning': '#ffff00',
            'error': '#ff4444'
        }
        
        # Track canvas items for cleanup
        self.code_items = []
        self.flow_items = []
        self.memory_items = []
    
    def set_main_window(self, main_window):
        """Set reference to main window"""
        self.main_window = main_window
    
    def set_trace(self, trace: List[Dict]):
        """Set execution trace to animate"""
        self.execution_trace = trace
        self.current_step = 0
    
    def set_speed(self, speed_ms: int):
        """Set animation speed"""
        self.animation_speed = speed_ms
    
    def start_animation(self, on_complete=None):
        """Start the animation"""
        self.is_animating = True
        self.current_step = 0
        self.animation_callback = on_complete
        self._clear_all()
        self._draw_code_lines()
        self._animate_frame()
    
    def stop_animation(self):
        """Stop the animation"""
        self.is_animating = False
    
    def reset_animation(self):
        """Reset animation"""
        self.stop_animation()
        self.current_step = 0
        self._clear_all()
        self._draw_code_lines()
    
    def _clear_all(self):
        """Clear all canvas items"""
        for item in self.code_items:
            self.code_canvas.delete(item)
        for item in self.flow_items:
            self.flow_canvas.delete(item)
        for item in self.memory_items:
            self.memory_canvas.delete(item)
        
        self.code_items = []
        self.flow_items = []
        self.memory_items = []
    
    def _draw_code_lines(self):
        """Draw code line numbers"""
        self.code_canvas.delete('all')
        self.code_items = []
        
        y = self.code_y
        for i in range(1, 20):
            item = self.code_canvas.create_text(
                self.code_x, y,
                text=f"{i:3d} │",
                fill=self.colors['text_dim'],
                font=('Consolas', 11),
                anchor='nw'
            )
            self.code_items.append(item)
            y += self.line_height
    
    def _animate_frame(self):
        """Animate one frame"""
        if not self.is_animating:
            return
        
        if self.current_step >= len(self.execution_trace):
            self.is_animating = False
            if self.animation_callback:
                self.animation_callback()
            return
        
        step = self.execution_trace[self.current_step]
        
        self._highlight_code_line(step.get('line', self.current_step + 1))
        self._update_flow_chart(step)
        self._update_memory(step.get('variables', {}))
        
        self.current_step += 1
        self.code_canvas.after(self.animation_speed, self._animate_frame)
    
    def _highlight_code_line(self, line_num: int):
        """Highlight current code line"""
        # Clear previous highlights
        self.code_canvas.delete('highlight')
        
        y = self.code_y + (line_num - 1) * self.line_height
        
        # Draw highlight box
        item = self.code_canvas.create_rectangle(
            self.code_x - 5, y - 3,
            self.code_x + 180, y + self.line_height - 3,
            outline=self.colors['highlight'],
            width=2,
            fill=self.colors['highlight_box'],
            tags='highlight'
        )
        self.code_items.append(item)
        
        # Draw arrow
        item = self.code_canvas.create_text(
            self.code_x - 25, y + self.line_height // 2,
            text="→",
            fill=self.colors['highlight'],
            font=('Consolas', 14, 'bold'),
            tags='highlight'
        )
        self.code_items.append(item)
    
    def _update_flow_chart(self, step: Dict):
        """Update flow chart"""
        self.flow_canvas.delete('all')
        self.flow_items = []
        
        y = self.flow_y
        
        # Draw START
        self._draw_flow_box(0, y, "START", self.colors['info'])
        y += self.box_height + self.box_spacing
        
        # Draw current step
        operation = step.get('operation', '')
        details = step.get('details', {})
        
        if operation == 'VAR_DECL':
            text = f"{details.get('variable', 'var')} = {details.get('value', '0')}"
            self._draw_flow_box(0, y, text, self.colors['highlight'])
        elif operation == 'ASSIGN':
            text = f"{details.get('variable', 'var')} = {details.get('value', '?')}"
            self._draw_flow_box(0, y, text, self.colors['warning'])
        elif operation == 'CONDITION':
            self._draw_flow_diamond(0, y, "if (?)", self.colors['warning'])
        elif operation == 'PRINT':
            self._draw_flow_box(0, y, "print()", self.colors['info'])
        elif operation == 'LOOP':
            self._draw_flow_box(0, y, "loop", self.colors['warning'])
        elif operation == 'RETURN':
            self._draw_flow_box(0, y, "return", self.colors['info'])
        
        y += self.box_height + self.box_spacing
        
        # Draw END
        self._draw_flow_box(0, y, "END", self.colors['info'])
    
    def _draw_flow_box(self, x_offset: int, y: int, text: str, color: str):
        """Draw flow chart box"""
        x = self.flow_x + x_offset
        
        item = self.flow_canvas.create_rectangle(
            x - self.box_width//2, y - self.box_height//2,
            x + self.box_width//2, y + self.box_height//2,
            outline=color,
            width=2
        )
        self.flow_items.append(item)
        
        item = self.flow_canvas.create_text(
            x, y,
            text=text,
            fill=color,
            font=('Consolas', 10, 'bold')
        )
        self.flow_items.append(item)
    
    def _draw_flow_diamond(self, x_offset: int, y: int, text: str, color: str):
        """Draw flow chart diamond"""
        x = self.flow_x + x_offset
        w = self.box_width // 2
        h = self.box_height // 2
        
        points = [x, y-h, x+w, y, x, y+h, x-w, y]
        
        item = self.flow_canvas.create_polygon(
            points,
            outline=color,
            width=2
        )
        self.flow_items.append(item)
        
        item = self.flow_canvas.create_text(
            x, y,
            text=text,
            fill=color,
            font=('Consolas', 10, 'bold')
        )
        self.flow_items.append(item)
    
    def _update_memory(self, variables: Dict):
        """Update memory display"""
        self.memory_canvas.delete('all')
        self.memory_items = []
        
        mem_x = 20
        mem_y = 20
        
        # Header
        item = self.memory_canvas.create_text(
            mem_x, mem_y,
            text="Address    │ Variable │ Type │ Value",
            fill=self.colors['info'],
            font=('Consolas', 10, 'bold'),
            anchor='nw'
        )
        self.memory_items.append(item)
        mem_y += 25
        
        # Separator
        item = self.memory_canvas.create_line(
            mem_x, mem_y, 350, mem_y,
            fill=self.colors['text_dim']
        )
        self.memory_items.append(item)
        mem_y += 10
        
        # Variables
        address = 0x1000
        for var_name, var_info in variables.items():
            if isinstance(var_info, dict):
                value = str(var_info.get('value', '?'))
                var_type = var_info.get('type', 'int')
            else:
                value = str(var_info)
                var_type = 'int'
            
            text = f"0x{address:04X}   │ {var_name:<8} │ {var_type:<4} │ {value}"
            
            item = self.memory_canvas.create_text(
                mem_x, mem_y,
                text=text,
                fill=self.colors['text'],
                font=('Consolas', 10),
                anchor='nw'
            )
            self.memory_items.append(item)
            
            address += 4
            mem_y += 20