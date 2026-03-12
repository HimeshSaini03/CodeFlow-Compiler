"""
Retro Terminal Style Renderer
Green glowing text on black background (like old CRT monitors)
"""

import tkinter as tk
from typing import Optional


class RetroTerminal(tk.Canvas):
    """
    Retro terminal-style canvas with glowing green text
    Simulates old CRT monitor aesthetic
    """
    
    def __init__(self, parent, width=800, height=600, **kwargs):
        super().__init__(
            parent,
            width=width,
            height=height,
            bg='#000000',
            highlightthickness=0,
            **kwargs
        )
        
        # Retro terminal colors
        self.colors = {
            'bg': '#000000',
            'text': '#00ff00',
            'text_dim': '#008800',
            'highlight': '#00ff00',
            'glow': '#004400',
            'error': '#ff0000',
            'warning': '#ffff00',
            'info': '#00ffff'
        }
        
        # Configure text styles
        self.font_main = ('Consolas', 12)
        self.font_bold = ('Consolas', 12, 'bold')
        self.font_small = ('Consolas', 10)
        
        # Scanline effect (optional)
        self.show_scanlines = True
        self._draw_scanlines()
    
    def _draw_scanlines(self):
        """Draw CRT scanline effect"""
        if self.show_scanlines:
            for i in range(0, self.winfo_reqheight(), 4):
                self.create_line(
                    0, i, self.winfo_reqwidth(), i,
                    fill='#001100',
                    tags='scanline'
                )
    
    def draw_text(self, x: int, y: int, text: str, 
                  color: Optional[str] = None, 
                  font: Optional[tuple] = None,
                  glow: bool = True,
                  tags: str = '') -> int:
        """Draw glowing text"""
        color = color or self.colors['text']
        font = font or self.font_main
        
        text_id = self.create_text(
            x, y,
            text=text,
            fill=color,
            font=font,
            anchor='nw',
            tags=tags
        )
        
        # Add glow effect (multiple layers)
        if glow:
            for offset in range(1, 4):
                self.create_text(
                    x, y,
                    text=text,
                    fill=self.colors['glow'],
                    font=font,
                    anchor='nw',
                    tags=f'{tags}_glow'
                )
                self.lower(f'{tags}_glow', text_id)
        
        return text_id
    
    def draw_box(self, x1: int, y1: int, x2: int, y2: int,
                 color: Optional[str] = None,
                 width: int = 2,
                 glow: bool = True,
                 tags: str = '') -> int:
        """Draw glowing box"""
        color = color or self.colors['highlight']
        
        box_id = self.create_rectangle(
            x1, y1, x2, y2,
            outline=color,
            width=width,
            tags=tags
        )
        
        # Add glow effect
        if glow:
            for offset in range(1, 3):
                self.create_rectangle(
                    x1-offset, y1-offset, x2+offset, y2+offset,
                    outline=self.colors['glow'],
                    width=1,
                    tags=f'{tags}_glow'
                )
                self.lower(f'{tags}_glow', box_id)
        
        return box_id
    
    def draw_line(self, x1: int, y1: int, x2: int, y2: int,
                  color: Optional[str] = None,
                  width: int = 2,
                  dashed: bool = False,
                  tags: str = '') -> int:
        """Draw line (for flow arrows)"""
        color = color or self.colors['text']
        
        if dashed:
            line_id = self.create_line(
                x1, y1, x2, y2,
                fill=color,
                width=width,
                dash=(5, 5),
                tags=tags
            )
        else:
            line_id = self.create_line(
                x1, y1, x2, y2,
                fill=color,
                width=width,
                tags=tags
            )
        
        return line_id
    
    def draw_arrow(self, x1: int, y1: int, x2: int, y2: int,
                   color: Optional[str] = None,
                   width: int = 2,
                   tags: str = '') -> int:
        """Draw arrow (for flow direction)"""
        color = color or self.colors['text']
        
        arrow_id = self.create_line(
            x1, y1, x2, y2,
            fill=color,
            width=width,
            arrow=tk.LAST,
            tags=tags
        )
        
        return arrow_id
    
    def draw_diamond(self, x: int, y: int, width: int, height: int,
                     color: Optional[str] = None,
                     tags: str = '') -> int:
        """Draw diamond shape (for decisions)"""
        color = color or self.colors['highlight']
        
        points = [
            x, y - height//2,
            x + width//2, y,
            x, y + height//2,
            x - width//2, y
        ]
        
        diamond_id = self.create_polygon(
            points,
            outline=color,
            width=2,
            tags=tags
        )
        
        return diamond_id
    
    def clear(self):
        """Clear all items from canvas"""
        self.delete('all')
        self._draw_scanlines()
    
    def clear_items(self, tags: str):
        """Clear items with specific tags"""
        self.delete(tags)
    
    def animate_color(self, item_id: int, from_color: str, to_color: str,
                      duration: int = 500):
        """Animate color change"""
        self.itemconfig(item_id, fill=to_color, outline=to_color)
    
    def pulse(self, item_id: int, color: str, pulses: int = 2):
        """Pulse effect on item"""
        def _pulse(count):
            if count <= 0:
                return
            current = self.itemcget(item_id, 'outline')
            new_color = color if current != color else self.colors['highlight']
            self.itemconfig(item_id, outline=new_color)
            self.after(300, lambda: _pulse(count - 1))
        
        _pulse(pulses)