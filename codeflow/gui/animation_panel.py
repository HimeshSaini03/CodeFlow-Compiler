"""
Animation Panel for CodeFlow GUI
Clean, organized execution visualization
"""

import tkinter as tk
from tkinter import ttk
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ai_agent.visualization.retro_terminal import RetroTerminal
from ai_agent.visualization.execution_animator import ExecutionAnimator


class AnimationPanel(ttk.Frame):
    """Clean animation panel with organized layout"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.configure(style="TFrame")
        
        self.animator = None
        self.main_window = None
        
        self._create_ui()
    
    def _create_ui(self):
        """Create clean, organized UI"""
        # ========== HEADER ==========
        header_frame = ttk.Frame(self)
        header_frame.pack(fill=tk.X, padx=15, pady=10)
        
        # Title (LEFT)
        ttk.Label(
            header_frame,
            text="🎬 EXECUTION ANIMATION",
            style="Header.TLabel",
            font=("Segoe UI", 14, "bold")
        ).pack(side=tk.LEFT)
        
        # Speed Control (CENTER)
        speed_frame = ttk.Frame(header_frame)
        speed_frame.pack(side=tk.LEFT, padx=30)
        
        ttk.Label(
            speed_frame,
            text="Speed:",
            style="TLabel"
        ).pack(side=tk.LEFT, padx=5)
        
        self.speed_var = tk.IntVar(value=800)
        speed_scale = ttk.Scale(
            speed_frame,
            from_=200,
            to=1500,
            variable=self.speed_var,
            orient=tk.HORIZONTAL,
            length=150,
            command=self._on_speed_change
        )
        speed_scale.pack(side=tk.LEFT)
        
        # Control Buttons (RIGHT)
        btn_frame = ttk.Frame(header_frame)
        btn_frame.pack(side=tk.RIGHT)
        
        self.btn_start = ttk.Button(
            btn_frame,
            text="▶ Start",
            command=self._start_animation,
            width=10
        )
        self.btn_start.pack(side=tk.LEFT, padx=5)
        
        self.btn_pause = ttk.Button(
            btn_frame,
            text="⏸ Pause",
            command=self._pause_animation,
            width=10,
            state=tk.DISABLED
        )
        self.btn_pause.pack(side=tk.LEFT, padx=5)
        
        self.btn_reset = ttk.Button(
            btn_frame,
            text="🔁 Reset",
            command=self._reset_animation,
            width=10
        )
        self.btn_reset.pack(side=tk.LEFT, padx=5)
        
        # ========== MAIN CONTENT (Two Columns) ==========
        content_frame = ttk.Frame(self)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)
        
        # LEFT COLUMN: Code View
        left_frame = ttk.LabelFrame(content_frame, text="📝 Source Code", padding=10)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        self.code_canvas = tk.Canvas(
            left_frame,
            bg="#0a0a0a",
            highlightthickness=0,
            width=400
        )
        self.code_canvas.pack(fill=tk.BOTH, expand=True)
        
        # RIGHT COLUMN: Flow Chart + Memory
        right_frame = ttk.Frame(content_frame)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        # Top Right: Flow Chart
        flow_frame = ttk.LabelFrame(right_frame, text="🔀 Execution Flow", padding=10)
        flow_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        self.flow_canvas = tk.Canvas(
            flow_frame,
            bg="#0a0a0a",
            highlightthickness=0,
            width=400
        )
        self.flow_canvas.pack(fill=tk.BOTH, expand=True)
        
        # Bottom Right: Memory
        memory_frame = ttk.LabelFrame(right_frame, text="💾 Memory", padding=10)
        memory_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.memory_canvas = tk.Canvas(
            memory_frame,
            bg="#0a0a0a",
            highlightthickness=0,
            height=150
        )
        self.memory_canvas.pack(fill=tk.X)
        
        # ========== STATUS BAR ==========
        self.status_label = ttk.Label(
            self,
            text="Click 'Start' to begin animation",
            style="TLabel"
        )
        self.status_label.pack(fill=tk.X, padx=15, pady=5)
        
        # Initialize animator
        self.animator = ExecutionAnimator(self.code_canvas, self.flow_canvas, self.memory_canvas)
    
    def set_main_window(self, main_window):
        """Set reference to main window"""
        self.main_window = main_window
        if self.animator:
            self.animator.set_main_window(main_window)
    
    def _on_speed_change(self, value):
        """Handle speed slider change"""
        speed = int(float(value))
        if self.animator:
            self.animator.set_speed(speed)
    
    def _start_animation(self):
        """Start animation"""
        try:
            if self.main_window is None:
                parent = self.master
                while parent is not None:
                    if hasattr(parent, 'compiler'):
                        self.main_window = parent
                        break
                    parent = parent.master
            
            if self.main_window and hasattr(self.main_window, 'compiler'):
                compiler = self.main_window.compiler
                editor = self.main_window.editor
                source_code = editor.get(1.0, tk.END)
                
                result = compiler.compile(source_code)
                
                if not result.success:
                    self.status_label.config(text=f"❌ Compilation failed: {result.errors[0]}")
                    return
                
                if hasattr(self.main_window, 'ai_agent_panel') and self.main_window.ai_agent_panel:
                    if self.main_window.ai_agent_panel.ai_agent:
                        trace = self.main_window.ai_agent_panel.ai_agent.get_step_by_step()
                        
                        if self.animator:
                            self.animator.set_trace(trace)
                            self.animator.set_speed(self.speed_var.get())
                            self.animator.start_animation(on_complete=self._on_animation_complete)
                            
                            self.btn_start.config(state=tk.DISABLED)
                            self.btn_pause.config(state=tk.NORMAL)
                            self.status_label.config(text="▶ Animating...")
                    else:
                        self.status_label.config(text="❌ Run AI Agent analysis first")
                else:
                    self.status_label.config(text="❌ AI Agent not available")
            else:
                self.status_label.config(text="❌ Could not access compiler")
        
        except Exception as e:
            self.status_label.config(text=f"❌ Error: {str(e)}")
            import traceback
            traceback.print_exc()
    
    def _pause_animation(self):
        """Pause animation"""
        if self.animator:
            self.animator.stop_animation()
            self.btn_start.config(state=tk.NORMAL)
            self.btn_pause.config(state=tk.DISABLED)
            self.status_label.config(text="⏸ Paused")
    
    def _reset_animation(self):
        """Reset animation"""
        if self.animator:
            self.animator.reset_animation()
            self.btn_start.config(state=tk.NORMAL)
            self.btn_pause.config(state=tk.DISABLED)
            self.status_label.config(text="🔁 Reset. Click 'Start' to begin")
    
    def _on_animation_complete(self):
        """Called when animation completes"""
        self.btn_start.config(state=tk.NORMAL)
        self.btn_pause.config(state=tk.DISABLED)
        self.status_label.config(text="✅ Animation complete!")