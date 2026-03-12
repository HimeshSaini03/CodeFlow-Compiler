"""
Flowchart View Overlay — Full Screen
Control Flow Diagram with Arrows, Branches, and Loops
"""

import tkinter as tk
from tkinter import ttk

from compiler.ast_nodes import (
    ProgramNode,
    FunctionNode,
    BlockNode,
    VarDeclNode,
    AssignNode,
    ArrayAssignNode,
    PrintNode,
    ReturnNode,
    IfNode,
    WhileNode,
    ExpressionStmtNode
)


class FlowchartOverlay(tk.Toplevel):
    """Full-screen flowchart visualization overlay"""
    
    def __init__(self, parent, compiler):
        super().__init__(parent)
        self.title("Flowchart View — CodeFlow")
        self.geometry("1400x900")
        self.configure(bg="#1e1e1e")
        
        self.compiler = compiler
        self.last_result = None
        
        self.transient(parent)
        
        self._create_header()
        self._create_content()
    
    def _create_header(self):
        """Create header with back button"""
        header = ttk.Frame(self)
        header.pack(fill=tk.X, padx=20, pady=15)
        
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
        
        ttk.Label(
            header,
            text="🔀 CONTROL FLOW DIAGRAM",
            style="Header.TLabel",
            font=("Segoe UI", 14, "bold")
        ).pack(side=tk.LEFT, padx=20)
        
        self.status_label = tk.Label(
            header,
            text="● Compile code to see flowchart",
            bg="#1e1e1e",
            fg="#858585",
            font=("Segoe UI", 11)
        )
        self.status_label.pack(side=tk.RIGHT)
    
    def _create_content(self):
        """Create flowchart content"""
        content = ttk.Frame(self)
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        self.canvas = tk.Canvas(
            content,
            bg="#1e1e1e",
            highlightthickness=0,
            scrollregion=(0, 0, 4000, 4000)
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        h_scroll = ttk.Scrollbar(content, orient=tk.HORIZONTAL, command=self.canvas.xview)
        h_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        
        v_scroll = ttk.Scrollbar(content, orient=tk.VERTICAL, command=self.canvas.yview)
        v_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.canvas.configure(xscrollcommand=h_scroll.set, yscrollcommand=v_scroll.set)
        self.canvas.bind("<MouseWheel>", self._on_mouse_wheel)
        
        self._draw_message("Compile your code first\nThen click 'Flowchart' to see the control flow diagram")
        
        controls = ttk.Frame(content)
        controls.pack(fill=tk.X, padx=5, pady=10)
        
        ttk.Button(controls, text="🔄 Refresh", command=self._on_refresh).pack(side=tk.LEFT, padx=5)
        ttk.Button(controls, text="🔁 Reset View", command=self._on_reset).pack(side=tk.LEFT, padx=5)
    
    def _on_mouse_wheel(self, event):
        if event.delta > 0:
            self.canvas.yview_scroll(-1, "units")
        else:
            self.canvas.yview_scroll(1, "units")
    
    def _draw_message(self, message):
        self.canvas.create_text(500, 200, text=message, fill="#858585", font=("Segoe UI", 12), justify=tk.CENTER)
    
    def _on_refresh(self):
        if self.last_result and self.last_result.ast:
            self.generate_from_ast(self.last_result.ast)
    
    def _on_reset(self):
        self.canvas.xview_moveto(0)
        self.canvas.yview_moveto(0)
    
    def update_result(self, result):
        self.last_result = result
        if result.success and result.ast:
            self.status_label.config(text="● Ready", fg="#4ec9b0")
            self.generate_from_ast(result.ast)
        else:
            self.status_label.config(text="● Compilation failed", fg="#f44747")
    
    def generate_from_ast(self, ast):
        """Generate complete flowchart with arrows and branches"""
        self.canvas.delete("all")
        
        if not ast or not ast.functions:
            self._draw_message("No functions found")
            return
        
        main_func = None
        for func in ast.functions:
            if func.name == "main":
                main_func = func
                break
        
        if not main_func:
            self._draw_message("No main() function found")
            return
        
        # Start drawing from center top
        start_x = 600
        start_y = 80
        
        # Draw START node
        self._draw_node("oval", "START", start_x, start_y, width=140, height=50)
        
        # Process function body
        self._process_block(main_func.body, start_x, start_y + 100)
        
        # Draw END node
        self._draw_node("oval", "END", start_x, 3500, width=140, height=50)
    
    def _process_block(self, block, x, y):
        """Process a block of statements"""
        current_y = y
        
        if not block or not block.statements:
            return current_y
        
        for stmt in block.statements:
            current_y = self._process_statement(stmt, x, current_y)
        
        return current_y
    
    def _process_statement(self, stmt, x, y):
        """Process a single statement and return next y position"""
        
        if isinstance(stmt, VarDeclNode):
            text = f"let {stmt.name}\n: {stmt.type}"
            self._draw_node("rectangle", text, x, y, width=180, height=70)
            return y + 120
        
        elif isinstance(stmt, AssignNode):
            text = f"{stmt.name} = ..."
            self._draw_node("rectangle", text, x, y, width=180, height=70)
            return y + 120
        
        elif isinstance(stmt, ArrayAssignNode):
            text = f"{stmt.name}[...] = ..."
            self._draw_node("rectangle", text, x, y, width=180, height=70)
            return y + 120
        
        elif isinstance(stmt, PrintNode):
            self._draw_node("rectangle", "print()", x, y, width=180, height=70)
            return y + 120
        
        elif isinstance(stmt, ReturnNode):
            self._draw_node("oval", "return", x, y, width=140, height=50)
            return y + 100
        
        elif isinstance(stmt, IfNode):
            return self._process_if(stmt, x, y)
        
        elif isinstance(stmt, WhileNode):
            return self._process_while(stmt, x, y)
        
        elif isinstance(stmt, ExpressionStmtNode):
            self._draw_node("rectangle", "expression", x, y, width=180, height=70)
            return y + 120
        
        else:
            self._draw_node("rectangle", "statement", x, y, width=180, height=70)
            return y + 120
    
    def _process_if(self, stmt, x, y):
        """Process if statement with True/False branches"""
        
        # Draw decision diamond
        self._draw_node("diamond", "if (?)", x, y, width=140, height=80)
        
        branch_y = y + 100
        merge_y = branch_y + 200
        
        # TRUE branch (left side)
        true_x = x - 200
        self._draw_arrow(x, y + 40, x, branch_y, "True")
        
        if stmt.then_block and stmt.then_block.statements:
            true_exit_y = self._process_block(stmt.then_block, true_x, branch_y)
        else:
            self._draw_node("rectangle", "(empty)", true_x, branch_y, width=120, height=50)
            true_exit_y = branch_y + 100
        
        # Draw arrow from true branch to merge point
        self._draw_arrow(true_x, true_exit_y, true_x, merge_y, "")
        self._draw_arrow(true_x, merge_y, x, merge_y, "")
        
        # FALSE branch (right side)
        false_x = x + 200
        self._draw_arrow(x, y + 40, x, branch_y, "False")
        
        if stmt.else_block and stmt.else_block.statements:
            false_exit_y = self._process_block(stmt.else_block, false_x, branch_y)
        else:
            self._draw_node("rectangle", "(skip)", false_x, branch_y, width=120, height=50)
            false_exit_y = branch_y + 100
        
        # Draw arrow from false branch to merge point
        self._draw_arrow(false_x, false_exit_y, false_x, merge_y, "")
        self._draw_arrow(false_x, merge_y, x, merge_y, "")
        
        return merge_y + 50
    
    def _process_while(self, stmt, x, y):
        """Process while loop with back-edge"""
        
        # Store loop start position for back-edge
        loop_start_y = y
        
        # Draw decision diamond
        self._draw_node("diamond", "while (?)", x, y, width=140, height=80)
        
        body_y = y + 100
        
        # TRUE branch (loop body) - goes down
        self._draw_arrow(x, y + 40, x, body_y, "True")
        
        if stmt.body and stmt.body.statements:
            body_exit_y = self._process_block(stmt.body, x, body_y)
        else:
            self._draw_node("rectangle", "(empty)", x, body_y, width=120, height=50)
            body_exit_y = body_y + 100
        
        # Draw loop back-edge (curved arrow from bottom to top)
        self._draw_loop_back(x, body_exit_y, x, y)
        
        # FALSE branch (exit) - goes right then down
        exit_y = body_exit_y + 100
        self._draw_arrow(x, y + 40, x + 250, y + 40, "False")
        self._draw_arrow(x + 250, y + 40, x + 250, exit_y, "")
        self._draw_arrow(x + 250, exit_y, x, exit_y, "")
        
        return exit_y + 50
    
    def _draw_node(self, shape, text, x, y, width=140, height=70):
        """Draw a flowchart node"""
        w = width // 2
        h = height // 2
        
        if shape == "oval":
            node_id = self.canvas.create_oval(
                x - w, y - h, x + w, y + h,
                outline="#007acc", fill="#2d2d2d", width=2
            )
        elif shape == "diamond":
            points = [x, y - h, x + w, y, x, y + h, x - w, y]
            node_id = self.canvas.create_polygon(
                points, outline="#007acc", fill="#2d2d2d", width=2
            )
        else:  # rectangle
            node_id = self.canvas.create_rectangle(
                x - w, y - h, x + w, y + h,
                outline="#007acc", fill="#2d2d2d", width=2
            )
        
        text_id = self.canvas.create_text(
            x, y,
            text=text,
            fill="#d4d4d4",
            font=("Segoe UI", 9),
            justify=tk.CENTER
        )
        
        return node_id
    
    def _draw_arrow(self, x1, y1, x2, y2, label=""):
        """Draw an arrow between two points"""
        # Draw line with arrow
        self.canvas.create_line(
            x1, y1, x2, y2,
            fill="#007acc", width=2, arrow=tk.LAST
        )
        
        # Add label if provided
        if label:
            mid_x = (x1 + x2) / 2 + 10
            mid_y = (y1 + y2) / 2 - 10
            self.canvas.create_text(
                mid_x, mid_y,
                text=label,
                fill="#4ec9b0",
                font=("Segoe UI", 8, "bold")
            )
    
    def _draw_loop_back(self, x1, y1, x2, y2):
        """Draw a curved loop back arrow"""
        # Create curved path for loop
        mid_x = x1 - 150
        mid_y = (y1 + y2) / 2
        
        # Draw curved line
        self.canvas.create_line(
            x1, y1,
            mid_x, y1,
            mid_x, y2,
            x2, y2,
            fill="#007acc", width=2, smooth=True, arrow=tk.LAST
        )
        
        # Add "loop" label
        self.canvas.create_text(
            mid_x - 15, mid_y,
            text="loop",
            fill="#cca700",
            font=("Segoe UI", 8, "bold")
        )
    
    def show(self):
        self.deiconify()
        self.lift()
        self.focus_force()
    
    def hide(self):
        self.withdraw()