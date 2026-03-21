"""
CodeFlow Main Window — Complete with AI Agent
Home Page: Code + Output
Overlays: Pipeline, Flowchart, Variables
NEW: AI Agent Tab
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import os
import sys
import subprocess
import queue

from .editor import CodeEditor
from .analysis_view import AnalysisView
from .ai_agent_panel import AIAgentPanel
from .pipeline_overlay import PipelineOverlay
from .flowchart_overlay import FlowchartOverlay
from .variables_overlay import VariablesOverlay
from compiler.compiler import CodeFlowCompiler


class MainWindow:
    """Main application with webpage-style navigation + AI Agent"""
    
    def __init__(self, root):
        
        self.root = root
        self.root.title("CodeFlow Workbench — Educational Compiler with AI Agent")
        self.root.geometry("1400x900")
        self.root.configure(bg="#1e1e1e")
        
        self.compiler = CodeFlowCompiler()
        self.current_file = None
        self.msg_queue = queue.Queue()
        
        # Overlay windows (hidden by default)
        self.pipeline_overlay = None
        self.flowchart_overlay = None
        self.variables_overlay = None
        
        # AI Agent
        self.ai_agent_panel = None
        
        # Configure styles
        self._setup_styles()
        
        # Create UI
        self._create_menu()
        self._create_toolbar()
        self._create_home_page()
        self._create_status_bar()
        
        # Load example
        self._load_example()
        
        # Start queue processor
        self._check_process_queue()

    def _setup_styles(self):
        """Configure clean dark theme"""
        style = ttk.Style()
        style.theme_use("clam")
        
        colors = {
            "bg_dark": "#1e1e1e",
            "bg_medium": "#252526",
            "bg_light": "#2d2d2d",
            "accent": "#007acc",
            "accent_hover": "#0098ff",
            "success": "#4ec9b0",
            "error": "#f44747",
            "text": "#d4d4d4",
            "text_muted": "#858585"
        }
        
        style.configure("TFrame", background=colors["bg_dark"])
        style.configure("TLabel", background=colors["bg_dark"], foreground=colors["text"], font=("Segoe UI", 10))
        style.configure("Header.TLabel", font=("Segoe UI", 12, "bold"), foreground=colors["accent"])
        
        style.configure("TButton", 
            background=colors["accent"],
            foreground="white",
            font=("Segoe UI", 10, "bold"),
            padding=(12, 6),
            borderwidth=0
        )
        style.map("TButton",
            background=[("active", colors["accent_hover"]), ("pressed", colors["accent"])]
        )
        
        style.configure("TNotebook", 
            background=colors["bg_medium"],
            borderwidth=0
        )
        style.configure("TNotebook.Tab",
            background=colors["bg_light"],
            foreground=colors["text"],
            font=("Segoe UI", 10),
            padding=(15, 5)
        )
        style.map("TNotebook.Tab",
            background=[("selected", colors["bg_dark"])],
            foreground=[("selected", colors["accent"])]
        )

    def _create_menu(self):
        """Create menu bar"""
        menubar = tk.Menu(self.root, tearoff=0, bg="#252526", fg="#d4d4d4")
        self.root.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0, bg="#252526", fg="#d4d4d4")
        file_menu.add_command(label="New File", command=self._new_file)
        file_menu.add_command(label="Open...", command=self._open_file)
        file_menu.add_command(label="Save", command=self._save_file)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        menubar.add_cascade(label="File", menu=file_menu)
        
        build_menu = tk.Menu(menubar, tearoff=0, bg="#252526", fg="#d4d4d4")
        build_menu.add_command(label="Compile", command=self._compile_only)
        build_menu.add_command(label="Run", command=self._run_program)
        menubar.add_cascade(label="Build", menu=build_menu)
        
        view_menu = tk.Menu(menubar, tearoff=0, bg="#252526", fg="#d4d4d4")
        view_menu.add_command(label="Pipeline View", command=self._show_pipeline)
        view_menu.add_command(label="Flowchart View", command=self._show_flowchart)
        view_menu.add_command(label="Variables View", command=self._show_variables)
        menubar.add_cascade(label="View", menu=view_menu)
        
        help_menu = tk.Menu(menubar, tearoff=0, bg="#252526", fg="#d4d4d4")
        help_menu.add_command(label="About", command=self._show_about)
        menubar.add_cascade(label="Help", menu=help_menu)

    def _create_toolbar(self):
        """Create clean toolbar"""
        toolbar = ttk.Frame(self.root)
        toolbar.pack(fill=tk.X, padx=10, pady=8)
        
        # Build buttons (LEFT)
        tk.Button(
            toolbar,
            text="⚙ Compile",
            command=self._compile_only,
            bg="#007acc",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            border=0,
            padx=20,
            pady=6,
            cursor="hand2"
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            toolbar,
            text="▶ Run",
            command=self._run_program,
            bg="#4ec9b0",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            border=0,
            padx=20,
            pady=6,
            cursor="hand2"
        ).pack(side=tk.LEFT, padx=5)
        
        # Separator
        ttk.Separator(toolbar, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=15)
        
        # View buttons (CENTER)
        tk.Button(
            toolbar,
            text="📊 Pipeline",
            command=self._show_pipeline,
            bg="#2d2d2d",
            fg="#d4d4d4",
            font=("Segoe UI", 10),
            border=0,
            padx=15,
            pady=6,
            cursor="hand2"
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            toolbar,
            text="🔀 Flowchart",
            command=self._show_flowchart,
            bg="#2d2d2d",
            fg="#d4d4d4",
            font=("Segoe UI", 10),
            border=0,
            padx=15,
            pady=6,
            cursor="hand2"
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            toolbar,
            text="📋 Variables",
            command=self._show_variables,
            bg="#2d2d2d",
            fg="#d4d4d4",
            font=("Segoe UI", 10),
            border=0,
            padx=15,
            pady=6,
            cursor="hand2"
        ).pack(side=tk.LEFT, padx=5)
        
        # Status indicator (RIGHT)
        self.status_indicator = tk.Label(
            toolbar,
            text="● Ready",
            bg="#1e1e1e",
            fg="#4ec9b0",
            font=("Segoe UI", 10, "bold"),
            padx=15,
            pady=6
        )
        self.status_indicator.pack(side=tk.RIGHT)

    def _create_home_page(self):
        """Create home page: Code Editor (left) + Output Tabs (right)"""
        
        # Main horizontal paned window
        main_paned = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        main_paned.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # LEFT PANEL: Code Editor (65% width)
        left_frame = ttk.Frame(main_paned)
        
        header = ttk.Label(left_frame, text="📝 SOURCE CODE", style="Header.TLabel")
        header.pack(anchor=tk.W, padx=10, pady=(0, 10))
        
        self.editor = CodeEditor(left_frame)
        self.editor.pack(fill=tk.BOTH, expand=True)
        
        main_paned.add(left_frame, weight=2)
        
        # RIGHT PANEL: Output Tabs (35% width)
        right_frame = ttk.Frame(main_paned)
        
        header = ttk.Label(right_frame, text="📤 OUTPUT & ANALYSIS", style="Header.TLabel")
        header.pack(anchor=tk.W, padx=10, pady=(0, 10))
        
        self.notebook = AnalysisView(right_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Add AI Agent Tab
        from .ai_agent_panel import AIAgentPanel
        self.ai_agent_panel = AIAgentPanel(self.notebook)
        self.ai_agent_panel.set_main_window(self)  # Pass reference
        self.notebook.add(self.ai_agent_panel, text="🤖 AI Agent")
        
        # Add Animation Tab
        from .animation_panel import AnimationPanel
        self.animation_panel = AnimationPanel(self.notebook)
        self.animation_panel.set_main_window(self)
        self.notebook.add(self.animation_panel, text="🎬 Animation")
        
        # Add Lifecycle Tab
        from .lifecycle_panel import LifecyclePanel
        self.lifecycle_panel = LifecyclePanel(self.notebook)
        self.lifecycle_panel.set_main_window(self)
        self.notebook.add(self.lifecycle_panel, text="🔄 Lifecycle")
        
        main_paned.add(right_frame, weight=1)
        
        # Store reference for overlays
        self.home_frame = main_paned

                
        
        # Add Animation Tab to notebook
        from .animation_panel import AnimationPanel
        self.animation_panel = AnimationPanel(self.notebook)
        self.animation_panel.set_main_window(self)
        self.notebook.add(self.animation_panel, text="🎬 Animation")
        
        # Add Chat Tab to AI Agent panel (as a sub-tab)
        from ai_agent.chat.chat_interface import ChatInterface
        self.chat_interface = ChatInterface(self.ai_agent_panel)
        self.chat_interface.set_main_window(self)

    def _create_status_bar(self):
        """Create status bar"""
        status_frame = ttk.Frame(self.root)
        status_frame.pack(side=tk.BOTTOM, fill=tk.X)
        
        self.status_label = tk.Label(
            status_frame,
            text="Ready",
            bg="#007acc",
            fg="white",
            font=("Segoe UI", 10),
            padx=15,
            pady=4,
            anchor=tk.W
        )
        self.status_label.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        self.file_info = tk.Label(
            status_frame,
            text="No file loaded",
            bg="#252526",
            fg="#858585",
            font=("Segoe UI", 9),
            padx=15,
            pady=4
        )
        self.file_info.pack(side=tk.LEFT)
        
        self.cursor_info = tk.Label(
            status_frame,
            text="Ln 1, Col 1",
            bg="#252526",
            fg="#858585",
            font=("Segoe UI", 9),
            padx=15,
            pady=4
        )
        self.cursor_info.pack(side=tk.RIGHT)
        
        self.editor.bind("<KeyRelease>", self._update_cursor_info)
        self.editor.bind("<ButtonRelease>", self._update_cursor_info)

    def _update_cursor_info(self, event=None):
        """Update cursor position"""
        pos = self.editor.index(tk.INSERT)
        line, col = pos.split('.')
        self.cursor_info.config(text=f"Ln {line}, Col {col}")

    def _update_status(self, message, status_type="info"):
        """Update status with color coding"""
        colors = {
            "info": "#007acc",
            "success": "#4ec9b0",
            "error": "#f44747",
            "warning": "#cca700"
        }
        self.status_label.config(text=message, bg=colors.get(status_type, "#007acc"))
        self.status_indicator.config(text=f"● {message}", fg=colors.get(status_type, "#4ec9b0"))

    # ========== OVERLAY NAVIGATION ==========
    
    def _show_pipeline(self):
        """Show Pipeline overlay (full screen)"""
        if self.pipeline_overlay is None or not self.pipeline_overlay.winfo_exists():
            self.pipeline_overlay = PipelineOverlay(self.root, self.compiler)
        self.pipeline_overlay.show()
    
    def _show_flowchart(self):
        """Show Flowchart overlay (full screen)"""
        if self.flowchart_overlay is None or not self.flowchart_overlay.winfo_exists():
            self.flowchart_overlay = FlowchartOverlay(self.root, self.compiler)
        self.flowchart_overlay.show()
    
    def _show_variables(self):
        """Show Variables overlay (full screen)"""
        if self.variables_overlay is None or not self.variables_overlay.winfo_exists():
            self.variables_overlay = VariablesOverlay(self.root, self.compiler)
        self.variables_overlay.show()
    
    def _hide_overlays(self):
        """Hide all overlays (return to home)"""
        if self.pipeline_overlay and self.pipeline_overlay.winfo_exists():
            self.pipeline_overlay.hide()
        if self.flowchart_overlay and self.flowchart_overlay.winfo_exists():
            self.flowchart_overlay.hide()
        if self.variables_overlay and self.variables_overlay.winfo_exists():
            self.variables_overlay.hide()

    # ========== FILE OPERATIONS ==========
    
    def _load_example(self):
        """Load example file"""
        example_path = os.path.join(os.path.dirname(__file__), "..", "examples", "test_01_hello.cf")
        if os.path.exists(example_path):
            with open(example_path, "r") as f:
                self.editor.insert(tk.END, f.read())
            self.current_file = example_path
            self.file_info.config(text=os.path.basename(example_path))

    def _new_file(self):
        """Create new file"""
        self.editor.delete(1.0, tk.END)
        self.current_file = None
        self.file_info.config(text="Untitled.cf")
        self._update_status("New file created", "info")

    def _open_file(self):
        """Open file"""
        file_path = filedialog.askopenfilename(
            title="Open CodeFlow File",
            filetypes=[("CodeFlow Files", "*.cf"), ("All Files", "*.*")]
        )
        if file_path:
            with open(file_path, "r") as f:
                self.editor.delete(1.0, tk.END)
                self.editor.insert(tk.END, f.read())
            self.current_file = file_path
            self.file_info.config(text=os.path.basename(file_path))
            self._update_status(f"Opened: {os.path.basename(file_path)}", "success")

    def _save_file(self):
        """Save file"""
        if not self.current_file:
            self.current_file = filedialog.asksaveasfilename(
                title="Save CodeFlow File",
                defaultextension=".cf",
                filetypes=[("CodeFlow Files", "*.cf"), ("All Files", "*.*")]
            )
        if self.current_file:
            with open(self.current_file, "w") as f:
                f.write(self.editor.get(1.0, tk.END))
            self.file_info.config(text=os.path.basename(self.current_file))
            self._update_status(f"Saved: {os.path.basename(self.current_file)}", "success")

    # ========== COMPILATION ==========
    
    def _compile_only(self):
        """Compile without running"""
        self._run_compilation(run_executable=False)

    def _run_program(self):
        """Compile and run"""
        self._run_compilation(run_executable=True)

    def _run_compilation(self, run_executable=False):
        """Run compilation"""
        source = self.editor.get(1.0, tk.END)
        self._update_status("Compiling...", "info")
        self.notebook.clear_all()
        
        def worker():
            result = self.compiler.compile(source)
            self.msg_queue.put((result, run_executable, source))
        
        threading.Thread(target=worker, daemon=True).start()

    def _check_process_queue(self):
        """Check compilation results"""
        try:
            result, run_exec, source = self.msg_queue.get_nowait()
            self._handle_compilation_result(result, run_exec, source)
        except queue.Empty:
            pass
        self.root.after(100, self._check_process_queue)

    # def _handle_compilation_result(self, result, run_executable, source):
    #     """Handle compilation result"""
    #     if result.success:
    #         self._update_status("Compilation Successful", "success")
    #         self.notebook.update_tab("Output", "✅ Compilation Successful")
    #         self.notebook.update_tab("Tokens", self._format_tokens(result.tokens))
    #         self.notebook.update_tab("AST", self._format_ast(result.ast))
    #         self.notebook.update_tab("C Code", result.c_code)
            
    #         # Update overlays with new data
    #         if self.pipeline_overlay and self.pipeline_overlay.winfo_exists():
    #             self.pipeline_overlay.update_result(result)
    #         if self.flowchart_overlay and self.flowchart_overlay.winfo_exists():
    #             self.flowchart_overlay.update_result(result)
    #         if self.variables_overlay and self.variables_overlay.winfo_exists():
    #             self.variables_overlay.update_result(result)
            
    #         if run_executable:
    #             self._execute_c_code(result.c_code)
    #     else:
    #         self._update_status("Compilation Failed", "error")
    #         error_msg = "\n".join([str(e) for e in result.errors])
    #         self.notebook.update_tab("Output", error_msg)

    def _handle_compilation_result(self, result, run_executable, source):
        """Handle compilation result"""
        if result.success:
            self._update_status("Compilation Successful", "success")
            self.notebook.update_tab("Output", "✅ Compilation Successful")
            self.notebook.update_tab("Tokens", self._format_tokens(result.tokens))
            self.notebook.update_tab("AST", self._format_ast(result.ast))
            self.notebook.update_tab("C Code", result.c_code)
            
            # Update overlays with new data
            if self.pipeline_overlay and self.pipeline_overlay.winfo_exists():
                self.pipeline_overlay.update_result(result)
            if self.flowchart_overlay and self.flowchart_overlay.winfo_exists():
                self.flowchart_overlay.update_result(result)
            if self.variables_overlay and self.variables_overlay.winfo_exists():
                self.variables_overlay.update_result(result)
            
            # Update Lifecycle panel
            if hasattr(self, 'lifecycle_panel') and self.lifecycle_panel:
                self.lifecycle_panel.update_result(result)
            
            if run_executable:
                self._execute_c_code(result.c_code)
        else:
            self._update_status("Compilation Failed", "error")
            error_msg = "\n".join([str(e) for e in result.errors])
            self.notebook.update_tab("Output", error_msg)

    def _execute_c_code(self, c_code):
        """Execute generated C code"""
        output_dir = os.path.join(os.path.dirname(__file__), "..", "output")
        os.makedirs(output_dir, exist_ok=True)
        c_path = os.path.join(output_dir, "generated.c")
        exe_path = os.path.join(output_dir, "program.exe" if os.name == "nt" else "program")
        
        with open(c_path, "w") as f:
            f.write(c_code)
        
        try:
            subprocess.run(["gcc", c_path, "-o", exe_path], check=True, capture_output=True)
            process = subprocess.run([exe_path], capture_output=True, text=True, timeout=5)
            
            output = process.stdout
            if process.stderr:
                output += "\nErrors:\n" + process.stderr
            
            self.notebook.update_tab("Output", output)
            self._update_status("Execution Complete", "success")
            
        except subprocess.CalledProcessError as e:
            self.notebook.update_tab("Output", f"GCC Error: {e.stderr.decode()}")
            self._update_status("GCC Compilation Failed", "error")
        except FileNotFoundError:
            self.notebook.update_tab("Output", "GCC not found. Please install GCC.")
            self._update_status("GCC Not Found", "error")
        except Exception as e:
            self.notebook.update_tab("Output", f"Runtime Error: {str(e)}")
            self._update_status("Execution Failed", "error")

    def _show_about(self):
        """Show about dialog"""
        about_text = """
        CodeFlow Workbench
        Version 1.0
        
        Educational Compiler Framework
        for M.Tech Computer Science
        
        Features:
        - Complete Compilation Pipeline
        - Pipeline, Flowchart, Variables Overlays
        - NEW: AI Visual Agent
        - Multi-Language Code Generation (Coming)
        
        © 2024 Educational Project
        """
        messagebox.showinfo("About CodeFlow", about_text)

    def _format_tokens(self, tokens):
        """Format tokens for display"""
        lines = ["TOKEN STREAM", "=" * 60]
        for token in tokens:
            if token.type.name != "EOF":
                lines.append(f"{token.type.name:15} | {token.value:20} | Line {token.line}")
        return "\n".join(lines)

    def _format_ast(self, ast):
        """Format AST for display"""
        if not ast:
            return "No AST available"
        lines = ["ABSTRACT SYNTAX TREE", "=" * 60]
        lines.append(self._print_node(ast, 0))
        return "\n".join(lines)

    def _print_node(self, node, indent):
        """Print AST node recursively"""
        prefix = "  " * indent
        node_name = node.__class__.__name__
        lines = [f"{prefix}├─ {node_name}"]
        
        for attr in dir(node):
            if not attr.startswith('_') and attr not in ['__class__', '__dict__', '__weakref__']:
                val = getattr(node, attr)
                if isinstance(val, list):
                    for item in val:
                        if hasattr(item, '__class__'):
                            lines.append(self._print_node(item, indent + 1))
                elif hasattr(val, '__class__'):
                    lines.append(self._print_node(val, indent + 1))
        return "\n".join(lines)