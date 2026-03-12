"""
Lifecycle Visualization Panel
Shows complete compilation lifecycle like compiler Internals diagram
"""

import tkinter as tk
from tkinter import ttk


class LifecyclePanel(ttk.Frame):
    """
    Complete compilation lifecycle visualization
    Clean, organized, readable
    """
    
    def __init__(self, parent):
        super().__init__(parent)
        self.configure(style="TFrame")
        
        self.main_window = None
        
        self._create_ui()
    
    def _create_ui(self):
        """Create lifecycle visualization UI"""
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
            command=self._refresh
        ).pack(side=tk.RIGHT)
        
        # Main Canvas (Three Columns)
        canvas_frame = ttk.Frame(self)
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)
        
        self.canvas = tk.Canvas(
            canvas_frame,
            bg="#0a0a0a",
            highlightthickness=0
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbars
        v_scroll = ttk.Scrollbar(canvas_frame, orient=tk.VERTICAL, command=self.canvas.yview)
        v_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        h_scroll = ttk.Scrollbar(canvas_frame, orient=tk.HORIZONTAL, command=self.canvas.xview)
        h_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        
        self.canvas.configure(yscrollcommand=v_scroll.set, xscrollcommand=h_scroll.set)
        self.canvas.configure(scrollregion=(0, 0, 1400, 800))
        
        # Status
        self.status_label = ttk.Label(
            self,
            text="Compile code to see lifecycle visualization",
            style="TLabel"
        )
        self.status_label.pack(fill=tk.X, padx=15, pady=5)
    
    def set_main_window(self, main_window):
        """Set reference to main window"""
        self.main_window = main_window
    
    def _refresh(self):
        """Refresh visualization"""
        if self.main_window and hasattr(self.main_window, 'compiler'):
            self._draw_lifecycle()
    
    def _draw_lifecycle(self):
        """Draw complete lifecycle diagram"""
        self.canvas.delete('all')
        
        # Colors
        colors = {
            'bg': '#0a0a0a',
            'box_outline': '#00ff00',
            'box_fill': '#001100',
            'text': '#00ff00',
            'text_dim': '#006600',
            'arrow': '#00ff00',
            'info': '#00ffff',
            'warning': '#ffff00'
        }
        
        # Column positions
        col1_x = 50    # Source Code
        col2_x = 450   # Compiler Stages
        col3_x = 850   # Output
        
        y_start = 50
        box_height = 100
        box_width = 350
        spacing = 40
        
        # ========== COLUMN 1: SOURCE CODE ==========
        self._draw_column_header(col1_x, y_start - 30, "📝 SOURCE CODE", colors['info'])
        
        self._draw_box(
            col1_x, y_start, box_width, box_height,
            "function main() {\n  let x: int = 10;\n  print(x);\n  return 0;\n}",
            colors['box_outline'],
            colors['text']
        )
        
        # Arrow down
        self._draw_arrow(col1_x + box_width//2, y_start + box_height, 
                        col1_x + box_width//2, y_start + box_height + spacing)
        
        # ========== COLUMN 2: COMPILER STAGES ==========
        self._draw_column_header(col2_x, y_start - 30, "⚙️ COMPILER STAGES", colors['warning'])
        
        # Stage 1: Lexer
        self._draw_stage_box(col2_x, y_start, box_width, 60, 
                           "[LEXER]\n→ Tokenization\n→ Keywords, Identifiers",
                           colors['box_outline'])
        
        y_stage = y_start + 60 + spacing
        
        # Stage 2: Parser
        self._draw_stage_box(col2_x, y_stage, box_width, 60,
                           "[PARSER]\n→ Syntax Analysis\n→ AST Generation",
                           colors['box_outline'])
        
        y_stage += 60 + spacing
        
        # Stage 3: Semantic
        self._draw_stage_box(col2_x, y_stage, box_width, 60,
                           "[SEMANTIC]\n→ Type Checking\n→ Symbol Table",
                           colors['box_outline'])
        
        y_stage += 60 + spacing
        
        # Stage 4: CodeGen
        self._draw_stage_box(col2_x, y_stage, box_width, 60,
                           "[CODEGEN]\n→ C Code Generation\n→ Output .c file",
                           colors['box_outline'])
        
        # ========== COLUMN 3: OUTPUT ==========
        self._draw_column_header(col3_x, y_start - 30, "📤 OUTPUT", colors['info'])
        
        self._draw_box(
            col3_x, y_start, box_width, box_height,
            "// Generated C Code\nint main() {\n  int x = 10;\n  printf(\"%d\", x);\n  return 0;\n}",
            colors['box_outline'],
            colors['text']
        )
        
        # Arrow down to execution
        self._draw_arrow(col3_x + box_width//2, y_start + box_height,
                        col3_x + box_width//2, y_start + box_height + spacing)
        
        # Execution output
        self._draw_box(
            col3_x, y_start + box_height + spacing, box_width, 60,
            "EXECUTION OUTPUT:\n> 10",
            colors['info'],
            colors['info']
        )
        
        # Horizontal arrows between columns
        self._draw_horizontal_arrow(col1_x + box_width, y_start + box_height//2,
                                   col2_x, y_start + box_height//2)
        
        self._draw_horizontal_arrow(col2_x + box_width, y_start + box_height//2,
                                   col3_x, y_start + box_height//2)
        
        # Legend
        self._draw_legend(50, 700, colors)
    
    def _draw_column_header(self, x: int, y: int, text: str, color: str):
        """Draw column header"""
        self.canvas.create_text(
            x, y,
            text=text,
            fill=color,
            font=('Consolas', 12, 'bold'),
            anchor='nw'
        )
    
    def _draw_box(self, x: int, y: int, width: int, height: int, 
                  text: str, outline: str, text_color: str = None):
        """Draw text box"""
        text_color = text_color or outline
        
        self.canvas.create_rectangle(
            x, y, x + width, y + height,
            outline=outline,
            width=2
        )
        
        self.canvas.create_text(
            x + 10, y + 10,
            text=text,
            fill=text_color,
            font=('Consolas', 10),
            anchor='nw',
            justify=tk.LEFT
        )
    
    def _draw_stage_box(self, x: int, y: int, width: int, height: int,
                        text: str, outline: str):
        """Draw stage box"""
        self.canvas.create_rectangle(
            x, y, x + width, y + height,
            outline=outline,
            width=2
        )
        
        self.canvas.create_text(
            x + 10, y + 10,
            text=text,
            fill=outline,
            font=('Consolas', 10, 'bold'),
            anchor='nw',
            justify=tk.LEFT
        )
    
    def _draw_arrow(self, x1: int, y1: int, x2: int, y2: int):
        """Draw vertical arrow"""
        self.canvas.create_line(
            x1, y1, x2, y2,
            fill='#00ff00',
            width=2,
            arrow=tk.LAST
        )
    
    def _draw_horizontal_arrow(self, x1: int, y1: int, x2: int, y2: int):
        """Draw horizontal arrow"""
        self.canvas.create_line(
            x1, y1, x2, y2,
            fill='#00ff00',
            width=2,
            arrow=tk.LAST,
            dash=(5, 5)
        )
    
    def _draw_legend(self, x: int, y: int, colors: dict):
        """Draw legend"""
        self.canvas.create_text(
            x, y,
            text="LEGEND:",
            fill=colors['info'],
            font=('Consolas', 10, 'bold'),
            anchor='nw'
        )
        
        y += 25
        
        items = [
            ("Green boxes", "Compilation stages"),
            ("Dashed arrows", "Data flow"),
            ("Solid arrows", "Execution flow"),
            ("Cyan text", "Output/Results")
        ]
        
        for label, desc in items:
            self.canvas.create_text(
                x, y,
                text=f"• {label}: {desc}",
                fill=colors['text_dim'],
                font=('Consolas', 9),
                anchor='nw'
            )
            y += 20