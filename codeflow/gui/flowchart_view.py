"""
Control Flow Diagram Generator for CodeFlow.
Creates visual flowcharts from AST with dark theme.
"""

import tkinter as tk
from tkinter import ttk
from typing import Dict, List, Optional, Tuple
from compiler.ast_nodes import *


class FlowchartView(ttk.Frame):
    """
    Control Flow Diagram visualization panel.
    Generates flowchart from AST with clean dark theme.
    """
    
    def __init__(self, parent):
        super().__init__(parent)
        self.configure(style="TFrame")
        
        # Canvas for drawing flowchart
        self.canvas = tk.Canvas(
            self,
            bg="#1e1e1e",
            highlightthickness=0,
            scrollregion=(0, 0, 3000, 3000)
        )
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Scrollbars
        h_scroll = ttk.Scrollbar(self, orient=tk.HORIZONTAL, command=self.canvas.xview)
        h_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        
        v_scroll = ttk.Scrollbar(self, orient=tk.VERTICAL, command=self.canvas.yview)
        v_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.canvas.configure(xscrollcommand=h_scroll.set, yscrollcommand=v_scroll.set)
        
        # Mouse wheel scrolling
        self.canvas.bind("<MouseWheel>", self._on_mouse_wheel)
        self.canvas.bind("<ButtonPress-1>", self._on_scroll_press)
        self.canvas.bind("<B1-Motion>", self._on_scroll_drag)
        
        # Flowchart state
        self.nodes: Dict[int, dict] = {}
        self.edges: List[dict] = []
        self.node_counter = 0
        
        # Layout constants
        self.node_width = 140
        self.node_height = 70
        self.h_spacing = 60
        self.v_spacing = 100
        
        # Control buttons
        self._create_controls()
        
        # Animation state
        self.highlighted_node = None
    
    def _create_controls(self):
        """Create control buttons"""
        control_frame = ttk.Frame(self)
        control_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Button(
            control_frame,
            text="🔄 Regenerate",
            command=self._on_regenerate
        ).pack(side=tk.LEFT, padx=2)
        
        ttk.Button(
            control_frame,
            text="🔁 Reset View",
            command=self._on_reset
        ).pack(side=tk.LEFT, padx=2)
        
        ttk.Button(
            control_frame,
            text="🗑 Clear",
            command=self.clear
        ).pack(side=tk.RIGHT, padx=2)
        
        # Legend
        legend_frame = ttk.Frame(control_frame)
        legend_frame.pack(side=tk.RIGHT, padx=20)
        
        ttk.Label(legend_frame, text="Legend:", style="TLabel").pack(side=tk.LEFT, padx=5)
        
        # Legend items
        self._create_legend_dot(legend_frame, "#007acc", "Normal")
        self._create_legend_dot(legend_frame, "#4ec9b0", "Success")
        self._create_legend_dot(legend_frame, "#f44747", "Current")
    
    def _create_legend_dot(self, parent, color, label):
        """Create a legend color dot"""
        canvas = tk.Canvas(parent, width=16, height=16, bg="#1e1e1e", highlightthickness=0)
        canvas.create_oval(2, 2, 14, 14, outline=color, fill=color, width=2)
        canvas.pack(side=tk.LEFT, padx=2)
        ttk.Label(parent, text=label, style="TLabel").pack(side=tk.LEFT, padx=5)
    
    def _on_mouse_wheel(self, event):
        """Handle mouse wheel scrolling"""
        if event.delta > 0:
            self.canvas.yview_scroll(-1, "units")
        else:
            self.canvas.yview_scroll(1, "units")
    
    def _on_scroll_press(self, event):
        """Handle scroll press for drag scrolling"""
        self.canvas.scan_mark(event.x, event.y)
    
    def _on_scroll_drag(self, event):
        """Handle scroll drag"""
        self.canvas.scan_dragto(event.x, event.y, gain=1)
    
    def _on_regenerate(self):
        """Regenerate flowchart callback"""
        # Will be called from main window with new AST
        pass
    
    def _on_reset(self):
        """Reset view to top-left"""
        self.canvas.xview_moveto(0)
        self.canvas.yview_moveto(0)
        self._reset_highlights()
    
    def generate_from_ast(self, ast: ProgramNode):
        """Generate flowchart from AST"""
        self.canvas.delete("all")
        self.nodes.clear()
        self.edges.clear()
        self.node_counter = 0
        
        if not ast or not ast.functions:
            self._draw_message("No code to visualize\nCompile your code first")
            return
        
        # Find main function
        main_func = None
        for func in ast.functions:
            if func.name == "main":
                main_func = func
                break
        
        if not main_func:
            self._draw_message("No main() function found\nAdd: function main() { }")
            return
        
        # Generate flowchart
        start_x = 500
        start_y = 80
        
        # Start node
        self._create_node("oval", "START", start_x, start_y)
        
        # Process function body
        current_y = start_y + self.v_spacing
        current_y = self._process_block(main_func.body, start_x, current_y)
        
        # End node
        self._create_node("oval", "END", start_x, current_y + 50)
        
        # Draw all edges
        self._draw_edges()
        
        # Reset view
        self._on_reset()
    
    def _draw_message(self, message: str):
        """Draw message on empty canvas"""
        self.canvas.create_text(
            500, 200,
            text=message,
            fill="#858585",
            font=("Segoe UI", 12),
            justify=tk.CENTER
        )
    
    def _create_node(self, shape: str, text: str, x: int, y: int) -> int:
        """Create a flowchart node"""
        w = self.node_width // 2
        h = self.node_height // 2
        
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
        
        # Add text
        text_id = self.canvas.create_text(
            x, y,
            text=text,
            fill="#d4d4d4",
            font=("Segoe UI", 9),
            justify=tk.CENTER
        )
        
        # Store node info
        node_index = self.node_counter
        self.nodes[node_index] = {
            'shape_id': node_id,
            'text_id': text_id,
            'x': x,
            'y': y,
            'shape': shape,
            'text': text
        }
        self.node_counter += 1
        
        return node_index
    
    def _create_edge(self, from_node: int, to_node: int, label: str = "", is_curved: bool = False):
        """Create an edge between two nodes"""
        self.edges.append({
            'from': from_node,
            'to': to_node,
            'label': label,
            'is_curved': is_curved,
            'line_id': None,
            'text_id': None
        })
    
    def _draw_edges(self):
        """Draw all edges on canvas"""
        for edge in self.edges:
            from_node = self.nodes.get(edge['from'])
            to_node = self.nodes.get(edge['to'])
            
            if not from_node or not to_node:
                continue
            
            x1, y1 = from_node['x'], from_node['y']
            x2, y2 = to_node['x'], to_node['y']
            
            # Adjust for node shapes
            if from_node['shape'] != "diamond":
                y1 = from_node['y'] + self.node_height // 2
            if to_node['shape'] != "diamond":
                y2 = to_node['y'] - self.node_height // 2
            
            # Draw line
            if edge['is_curved']:
                # Curved line for loop back-edge
                mid_x = x1
                mid_y = y1 - 50
                edge['line_id'] = self.canvas.create_line(
                    x1, y1, mid_x, mid_y, x2, y2,
                    fill="#007acc", width=2, smooth=True, arrow=tk.LAST
                )
            else:
                edge['line_id'] = self.canvas.create_line(
                    x1, y1, x2, y2,
                    fill="#007acc", width=2, arrow=tk.LAST
                )
            
            # Add label
            if edge['label']:
                mid_x = (x1 + x2) / 2 + 15
                mid_y = (y1 + y2) / 2 - 10
                edge['text_id'] = self.canvas.create_text(
                    mid_x, mid_y,
                    text=edge['label'],
                    fill="#858585",
                    font=("Segoe UI", 8)
                )
    
    def _process_block(self, block: BlockNode, x: int, y: int) -> int:
        """Process a block of statements and return final y position"""
        current_y = y
        prev_node = None
        
        for i, stmt in enumerate(block.statements):
            node_index, current_y = self._process_statement(stmt, x, current_y, prev_node)
            prev_node = node_index
        
        return current_y
    
    def _process_statement(self, stmt: ASTNode, x: int, y: int, prev_node: Optional[int]) -> Tuple[int, int]:
        """Process a single statement and return node index and next y position"""
        
        if isinstance(stmt, VarDeclNode):
            node_index = self._create_node("rectangle", f"let {stmt.name}\n: {stmt.type}", x, y)
            if prev_node is not None:
                self._create_edge(prev_node, node_index, "")
            return node_index, y + self.v_spacing
        
        elif isinstance(stmt, AssignNode):
            node_index = self._create_node("rectangle", f"{stmt.name} = ...", x, y)
            if prev_node is not None:
                self._create_edge(prev_node, node_index, "")
            return node_index, y + self.v_spacing
        
        elif isinstance(stmt, ArrayAssignNode):
            node_index = self._create_node("rectangle", f"{stmt.name}[...] = ...", x, y)
            if prev_node is not None:
                self._create_edge(prev_node, node_index, "")
            return node_index, y + self.v_spacing
        
        elif isinstance(stmt, PrintNode):
            node_index = self._create_node("rectangle", "print(...)", x, y)
            if prev_node is not None:
                self._create_edge(prev_node, node_index, "")
            return node_index, y + self.v_spacing
        
        elif isinstance(stmt, ReturnNode):
            node_index = self._create_node("oval", "return", x, y)
            if prev_node is not None:
                self._create_edge(prev_node, node_index, "")
            return node_index, y + self.v_spacing
        
        elif isinstance(stmt, IfNode):
            return self._process_if(stmt, x, y, prev_node)
        
        elif isinstance(stmt, WhileNode):
            return self._process_while(stmt, x, y, prev_node)
        
        elif isinstance(stmt, ExpressionStmtNode):
            node_index = self._create_node("rectangle", "expression", x, y)
            if prev_node is not None:
                self._create_edge(prev_node, node_index, "")
            return node_index, y + self.v_spacing
        
        else:
            node_index = self._create_node("rectangle", "statement", x, y)
            if prev_node is not None:
                self._create_edge(prev_node, node_index, "")
            return node_index, y + self.v_spacing
    
    def _process_if(self, stmt: IfNode, x: int, y: int, prev_node: Optional[int]) -> Tuple[int, int]:
        """Process if statement with decision diamond"""
        
        # Decision node
        decision_node = self._create_node("diamond", "if\n(condition)", x, y)
        if prev_node is not None:
            self._create_edge(prev_node, decision_node, "")
        
        # True branch (left side)
        true_x = x - self.node_width - self.h_spacing
        true_y = y + self.v_spacing
        
        if stmt.then_block and stmt.then_block.statements:
            true_exit, true_y = self._process_block(stmt.then_block, true_x, true_y)
            self._create_edge(decision_node, true_exit, "True")
        else:
            true_exit = self._create_node("rectangle", "(empty)", true_x, true_y)
            self._create_edge(decision_node, true_exit, "True")
        
        # False branch (right side)
        false_x = x + self.node_width + self.h_spacing
        false_y = y + self.v_spacing
        
        if stmt.else_block and stmt.else_block.statements:
            false_exit, false_y = self._process_block(stmt.else_block, false_x, false_y)
            self._create_edge(decision_node, false_exit, "False")
        else:
            false_exit = self._create_node("rectangle", "(skip)", false_x, false_y)
            self._create_edge(decision_node, false_exit, "False")
        
        # Merge node
        merge_y = max(true_y, false_y) + self.v_spacing // 2
        merge_node = self._create_node("rectangle", "merge", x, merge_y)
        self._create_edge(true_exit, merge_node, "")
        self._create_edge(false_exit, merge_node, "")
        
        return merge_node, merge_y + self.v_spacing
    
    def _process_while(self, stmt: WhileNode, x: int, y: int, prev_node: Optional[int]) -> Tuple[int, int]:
        """Process while loop with back edge"""
        
        # Decision node
        decision_node = self._create_node("diamond", "while\n(condition)", x, y)
        if prev_node is not None:
            self._create_edge(prev_node, decision_node, "")
        
        # Loop body
        body_y = y + self.v_spacing
        
        if stmt.body and stmt.body.statements:
            body_exit, body_y = self._process_block(stmt.body, x, body_y)
            self._create_edge(decision_node, body_exit, "True")
            
            # Back edge to decision (loop)
            self._create_edge(body_exit, decision_node, "loop", is_curved=True)
        else:
            body_exit = self._create_node("rectangle", "(empty body)", x, body_y)
            self._create_edge(decision_node, body_exit, "True")
            self._create_edge(body_exit, decision_node, "loop", is_curved=True)
        
        # Exit node (False branch)
        exit_y = body_y + self.v_spacing
        exit_node = self._create_node("rectangle", "(continue)", x, exit_y)
        self._create_edge(decision_node, exit_node, "False")
        
        return exit_node, exit_y + self.v_spacing
    
    def highlight_node_by_line(self, line_number: int):
        """Highlight node corresponding to a source line"""
        self._reset_highlights()
        
        if not self.nodes:
            return
        
        # Map line numbers to nodes (simplified - just cycle through)
        node_ids = list(self.nodes.keys())
        if node_ids:
            node_index = (line_number - 1) % len(node_ids)
            node = self.nodes[node_ids[node_index]]
            
            # Highlight with green
            self.canvas.itemconfig(node['shape_id'], outline="#4ec9b0", width=4)
            self.highlighted_node = node['shape_id']
    
    def highlight_current_execution(self, node_index: int):
        """Highlight current execution node"""
        self._reset_highlights()
        
        if node_index in self.nodes:
            node = self.nodes[node_index]
            self.canvas.itemconfig(node['shape_id'], outline="#f44747", width=4, fill="#3d2d2d")
            self.highlighted_node = node['shape_id']
    
    def _reset_highlights(self):
        """Reset all node highlights to default"""
        for node in self.nodes.values():
            self.canvas.itemconfig(node['shape_id'], outline="#007acc", width=2, fill="#2d2d2d")
        self.highlighted_node = None
    
    def animate_execution_step(self, step_type: str, line_number: int):
        """Animate a single execution step"""
        self.highlight_node_by_line(line_number)
    
    def clear(self):
        """Clear the flowchart"""
        self.canvas.delete("all")
        self.nodes.clear()
        self.edges.clear()
        self.node_counter = 0
        self.highlighted_node = None
        self._draw_message("No flowchart\nClick 'Regenerate' after compilation")