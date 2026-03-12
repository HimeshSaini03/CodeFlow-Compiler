"""
Animation utilities for CodeFlow visualizations.
Provides smooth transitions, color effects, and timing controls.
"""

import tkinter as tk
from typing import Callable, Optional, List
import time

class AnimationController:
    """Controls animation timing and sequencing"""
    
    def __init__(self, canvas: tk.Canvas):
        self.canvas = canvas
        self.animations: List[dict] = []
        self.is_animating = False
        self.animation_speed = 1.0  # 1.0 = normal, 2.0 = fast, 0.5 = slow
    
    def set_speed(self, speed: float):
        """Set animation speed multiplier"""
        self.animation_speed = max(0.1, min(5.0, speed))
    
    def animate_color(self, item_id: int, from_color: str, to_color: str, 
                      duration: float = 0.3, callback: Optional[Callable] = None):
        """Animate color transition for a canvas item"""
        self.animations.append({
            'type': 'color',
            'item': item_id,
            'from': from_color,
            'to': to_color,
            'duration': duration / self.animation_speed,
            'callback': callback,
            'start_time': time.time()
        })
        if not self.is_animating:
            self._process_animations()
    
    def animate_move(self, item_id: int, from_pos: tuple, to_pos: tuple,
                     duration: float = 0.5, callback: Optional[Callable] = None):
        """Animate position transition for a canvas item"""
        self.animations.append({
            'type': 'move',
            'item': item_id,
            'from': from_pos,
            'to': to_pos,
            'duration': duration / self.animation_speed,
            'callback': callback,
            'start_time': time.time()
        })
        if not self.is_animating:
            self._process_animations()
    
    def animate_glow(self, item_id: int, color: str = "#00ff00", 
                     pulses: int = 2, callback: Optional[Callable] = None):
        """Animate glow effect (pulse color)"""
        self.animations.append({
            'type': 'glow',
            'item': item_id,
            'color': color,
            'original': self.canvas.itemcget(item_id, 'outline'),
            'pulses': pulses,
            'callback': callback,
            'start_time': time.time(),
            'pulse_count': 0
        })
        if not self.is_animating:
            self._process_animations()
    
    def _process_animations(self):
        """Process all pending animations"""
        self.is_animating = True
        self._animation_loop()
    
    def _animation_loop(self):
        """Main animation loop"""
        current_time = time.time()
        completed = []
        
        for i, anim in enumerate(self.animations):
            elapsed = current_time - anim['start_time']
            progress = min(1.0, elapsed / anim['duration'])
            
            if anim['type'] == 'color':
                color = self._interpolate_color(anim['from'], anim['to'], progress)
                self.canvas.itemconfig(anim['item'], outline=color, fill=color)
            
            elif anim['type'] == 'move':
                x1 = anim['from'][0] + (anim['to'][0] - anim['from'][0]) * progress
                y1 = anim['from'][1] + (anim['to'][1] - anim['from'][1]) * progress
                # Move item to new position
                bbox = self.canvas.bbox(anim['item'])
                if bbox:
                    dx = x1 - (bbox[0] + bbox[2]) / 2
                    dy = y1 - (bbox[1] + bbox[3]) / 2
                    self.canvas.move(anim['item'], dx, dy)
            
            elif anim['type'] == 'glow':
                pulse_progress = (progress * anim['pulses']) % 1.0
                glow_intensity = int(255 * (1 - abs(pulse_progress - 0.5) * 2))
                glow_color = f"#{glow_intensity:02x}{glow_intensity:02x}{glow_intensity:02x}"
                self.canvas.itemconfig(anim['item'], outline=anim['color'], width=3)
                
                if progress >= 1.0:
                    anim['pulse_count'] += 1
                    anim['start_time'] = current_time
                    if anim['pulse_count'] >= anim['pulses']:
                        self.canvas.itemconfig(anim['item'], outline=anim['original'], width=1)
                        completed.append(i)
                        if anim['callback']:
                            anim['callback']()
                        continue
            
            if progress >= 1.0 and anim['type'] != 'glow':
                completed.append(i)
                if anim['callback']:
                    anim['callback']()
        
        # Remove completed animations
        for i in reversed(completed):
            self.animations.pop(i)
        
        # Continue loop if animations remain
        if self.animations:
            self.canvas.after(16, self._animation_loop)  # ~60 FPS
        else:
            self.is_animating = False
    
    def _interpolate_color(self, color1: str, color2: str, t: float) -> str:
        """Interpolate between two hex colors"""
        def hex_to_rgb(hex_color: str) -> tuple:
            hex_color = hex_color.lstrip('#')
            return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        
        def rgb_to_hex(rgb: tuple) -> str:
            return '#{:02x}{:02x}{:02x}'.format(*rgb)
        
        rgb1 = hex_to_rgb(color1)
        rgb2 = hex_to_rgb(color2)
        
        interpolated = tuple(int(rgb1[i] + (rgb2[i] - rgb1[i]) * t) for i in range(3))
        return rgb_to_hex(interpolated)
    
    def clear(self):
        """Clear all pending animations"""
        self.animations.clear()
        self.is_animating = False


class FlowchartAnimator:
    """Specific animator for flowchart diagrams"""
    
    def __init__(self, canvas: tk.Canvas):
        self.canvas = canvas
        self.controller = AnimationController(canvas)
        self.current_node = None
        self.path_history: List[int] = []
    
    def highlight_node(self, node_id: int, color: str = "#4ec9b0"):
        """Highlight a flowchart node"""
        if self.current_node:
            # Reset previous node
            self.canvas.itemconfig(self.current_node, outline="#007acc", width=2)
        
        self.current_node = node_id
        self.canvas.itemconfig(node_id, outline=color, width=4)
        self.controller.animate_glow(node_id, color, pulses=1)
    
    def animate_path(self, from_node: int, to_node: int, color: str = "#4ec9b0"):
        """Animate path between two nodes"""
        # Get coordinates
        from_bbox = self.canvas.bbox(from_node)
        to_bbox = self.canvas.bbox(to_node)
        
        if from_bbox and to_bbox:
            from_pos = ((from_bbox[0] + from_bbox[2]) / 2, 
                       (from_bbox[1] + from_bbox[3]) / 2)
            to_pos = ((to_bbox[0] + to_bbox[2]) / 2, 
                     (to_bbox[1] + to_bbox[3]) / 2)
            
            # Draw animated arrow
            arrow = self.canvas.create_line(
                from_pos[0], from_pos[1], to_pos[0], to_pos[1],
                fill=color, width=3, arrow=tk.LAST, state=tk.HIDDEN
            )
            
            self.controller.animate_color(arrow, "#000000", color, 
                                         duration=0.3,
                                         callback=lambda: self.canvas.itemconfig(arrow, state=tk.NORMAL))
            
            self.path_history.append(arrow)
    
    def reset(self):
        """Reset all highlights"""
        if self.current_node:
            self.canvas.itemconfig(self.current_node, outline="#007acc", width=2)
            self.current_node = None
        
        # Clear path history
        for arrow in self.path_history:
            self.canvas.delete(arrow)
        self.path_history.clear()
        
        self.controller.clear()