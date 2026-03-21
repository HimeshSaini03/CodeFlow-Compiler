"""
Lifecycle Visualization Panel
Complete compilation lifecycle diagram
"""

import tkinter as tk
from tkinter import ttk


class LifecyclePanel(ttk.Frame):
    """Compilation lifecycle visualization"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.configure(style="TFrame")
        
        self.main_window = None
        self.last_result = None
        
        self._create_ui()
    
    def _create_ui(self):
        """Create lifecycle UI"""
        # Header
        header_frame = ttk.Frame(self)
        header_frame.pack(fill=tk.X, padx=15, pady=10)
        
        ttk.Label(
            header_frame,
            text="🔄 COMPILATION LIFECYCLE",
            style="Header.TLabel",
            font=("Segoe UI", 14, "bold")
        ).pack(side=tk.LEFT)
        
        ttk.Button(
            header_frame,
            text="🔄 Refresh",
            command=self.refresh
        ).pack(side=tk.RIGHT)
        
        # Canvas
        canvas_frame = ttk.Frame(self)
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)
        
        self.canvas = tk.Canvas(
            canvas_frame,
            bg='#0a0a0a',
            highlightthickness=0,
            scrollregion=(0, 0, 1400, 900)
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbars
        v_scroll = ttk.Scrollbar(canvas_frame, orient=tk.VERTICAL, command=self.canvas.yview)
        v_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        h_scroll = ttk.Scrollbar(canvas_frame, orient=tk.HORIZONTAL, command=self.canvas.xview)
        h_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        
        self.canvas.configure(yscrollcommand=v_scroll.set, xscrollcommand=h_scroll.set)
        
        # Mouse wheel
        self.canvas.bind("<MouseWheel>", self._on_mouse_wheel)
        
        # Status
        self.status_label = ttk.Label(
            self,
            text="Compile code then click 'Refresh'",
            style="TLabel"
        )
        self.status_label.pack(fill=tk.X, padx=15, pady=5)
        
        # Draw initial
        self._draw_placeholder()
    
    def set_main_window(self, main_window):
        """Set main window reference"""
        self.main_window = main_window
    
    def _on_mouse_wheel(self, event):
        """Handle mouse wheel"""
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    
    def _draw_placeholder(self):
        """Draw placeholder message"""
        self.canvas.delete('all')
        self.canvas.create_text(
            700, 400,
            text="Compile your code and click 'Refresh'\nto see the compilation lifecycle",
            fill='#006600',
            font=('Consolas', 14),
            justify=tk.CENTER
        )
    
    def refresh(self):
        """Refresh lifecycle visualization"""
        try:
            if self.main_window is None:
                parent = self.master
                while parent is not None:
                    if hasattr(parent, 'compiler'):
                        self.main_window = parent
                        break
                    parent = parent.master
            
            if self.main_window and hasattr(self.main_window, 'compiler'):
                self._draw_lifecycle()
                self.status_label.config(text="✅ Lifecycle visualization updated")
            else:
                self.status_label.config(text="❌ Could not access compiler")
        except Exception as e:
            self.status_label.config(text=f"❌ Error: {str(e)}")
    
    def update_result(self, result):
        """Update with compilation result"""
        self.last_result = result
        self.refresh()
    
    def _draw_lifecycle(self):
        """Draw complete lifecycle diagram"""
        self.canvas.delete('all')
        
        colors = {
            'box_outline': '#00ff00',
            'box_fill': '#001100',
            'text': '#00ff00',
            'text_dim': '#006600',
            'arrow': '#00ff00',
            'info': '#00ffff',
            'warning': '#ffff00'
        }
        
        # Column positions
        col1_x = 80
        col2_x = 500
        col3_x = 920
        
        y_start = 60
        box_height = 110
        box_width = 380
        spacing = 50
        
        # Column Headers
        self._draw_text(col1_x, y_start - 35, "📝 SOURCE CODE", colors['info'], 12)
        self._draw_text(col2_x, y_start - 35, "⚙️ COMPILER STAGES", colors['warning'], 12)
        self._draw_text(col3_x, y_start - 35, "📤 OUTPUT", colors['info'], 12)
        
        # Column 1: Source Code
        self._draw_box(col1_x, y_start, box_width, box_height,
                      "function main() {\n  let x: int = 10;\n  print(x);\n  return 0;\n}",
                      colors['box_outline'], colors['text'])
        
        # Arrow
        self._draw_arrow(col1_x + box_width//2, y_start + box_height,
                        col1_x + box_width//2, y_start + box_height + spacing)
        
        # Column 2: Stages
        stage_y = y_start
        stage_height = 65
        
        self._draw_stage(col2_x, stage_y, box_width, stage_height,
                        "[LEXER]\n→ Tokenization\n→ Keywords, Identifiers, Symbols",
                        colors['box_outline'])
        
        stage_y += stage_height + 20
        self._draw_arrow(col2_x + box_width//2, stage_y - 20,
                        col2_x + box_width//2, stage_y)
        
        self._draw_stage(col2_x, stage_y, box_width, stage_height,
                        "[PARSER]\n→ Syntax Analysis\n→ AST Generation",
                        colors['box_outline'])
        
        stage_y += stage_height + 20
        self._draw_arrow(col2_x + box_width//2, stage_y - 20,
                        col2_x + box_width//2, stage_y)
        
        self._draw_stage(col2_x, stage_y, box_width, stage_height,
                        "[SEMANTIC]\n→ Type Checking\n→ Symbol Table\n→ Validation",
                        colors['box_outline'])
        
        stage_y += stage_height + 20
        self._draw_arrow(col2_x + box_width//2, stage_y - 20,
                        col2_x + box_width//2, stage_y)
        
        self._draw_stage(col2_x, stage_y, box_width, stage_height,
                        "[CODEGEN]\n→ C Code Generation\n→ Output .c file",
                        colors['box_outline'])
        
        # Column 3: Output
        self._draw_box(col3_x, y_start, box_width, box_height,
                      "// Generated C Code\nint main() {\n  int x = 10;\n  printf(\"%d\", x);\n  return 0;\n}",
                      colors['box_outline'], colors['text'])
        
        # Arrow to execution
        self._draw_arrow(col3_x + box_width//2, y_start + box_height,
                        col3_x + box_width//2, y_start + box_height + spacing)
        
        # Execution output
        self._draw_box(col3_x, y_start + box_height + spacing, box_width, 70,
                      "EXECUTION OUTPUT:\n> 10",
                      colors['info'], colors['info'])
        
        # Horizontal arrows
        self._draw_h_arrow(col1_x + box_width, y_start + box_height//2,
                          col2_x, y_start + box_height//2)
        
        self._draw_h_arrow(col2_x + box_width, y_start + box_height//2,
                          col3_x, y_start + box_height//2)
        
        # Legend
        self._draw_legend(80, 850, colors)
    
    def _draw_text(self, x: int, y: int, text: str, color: str, size: int = 10):
        """Draw text"""
        self.canvas.create_text(x, y, text=text, fill=color,
                               font=('Consolas', size, 'bold'), anchor='nw')
    
    def _draw_box(self, x: int, y: int, width: int, height: int,
                  text: str, outline: str, text_color: str):
        """Draw text box"""
        self.canvas.create_rectangle(x, y, x + width, y + height,
                                    outline=outline, width=2)
        self.canvas.create_text(x + 10, y + 10, text=text, fill=text_color,
                               font=('Consolas', 10), anchor='nw', justify=tk.LEFT)
    
    def _draw_stage(self, x: int, y: int, width: int, height: int,
                    text: str, outline: str):
        """Draw stage box"""
        self.canvas.create_rectangle(x, y, x + width, y + height,
                                    outline=outline, width=2)
        self.canvas.create_text(x + 10, y + 10, text=text, fill=outline,
                               font=('Consolas', 10, 'bold'), anchor='nw', justify=tk.LEFT)
    
    def _draw_arrow(self, x1: int, y1: int, x2: int, y2: int):
        """Draw vertical arrow"""
        self.canvas.create_line(x1, y1, x2, y2, fill='#00ff00',
                               width=2, arrow=tk.LAST)
    
    def _draw_h_arrow(self, x1: int, y1: int, x2: int, y2: int):
        """Draw horizontal arrow"""
        self.canvas.create_line(x1, y1, x2, y2, fill='#00ff00',
                               width=2, arrow=tk.LAST, dash=(5, 5))
    
    def _draw_legend(self, x: int, y: int, colors: dict):
        """Draw legend"""
        self._draw_text(x, y, "LEGEND:", colors['info'], 10)
        y += 25
        
        items = [
            "Green boxes = Compilation stages",
            "Dashed arrows = Data flow",
            "Solid arrows = Execution flow",
            "Cyan text = Output/Results"
        ]
        
        for item in items:
            self._draw_text(x, y, f"• {item}", colors['text_dim'], 9)
            y += 20