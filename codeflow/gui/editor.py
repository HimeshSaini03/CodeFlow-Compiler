import tkinter as tk
from tkinter import ttk

class CodeEditor(tk.Text):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self.configure(
            font=("Consolas", 11),
            bg="#1e1e1e",
            fg="#d4d4d4",
            insertbackground="#ffffff",
            selectbackground="#264f78",
            wrap=tk.NONE,
            undo=True,
            padx=10,
            pady=10
        )
        
        # Line numbers canvas
        self.line_numbers = tk.Canvas(
            parent, 
            width=50, 
            bg="#252526",
            highlightthickness=0,
            borderwidth=0
        )
        self.line_numbers.pack(side=tk.LEFT, fill=tk.Y)
        
        # Scrollbar
        self.scrollbar = ttk.Scrollbar(parent, orient=tk.VERTICAL, command=self.yview)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.configure(yscrollcommand=self._on_scroll)
        self.bind("<KeyRelease>", self._on_key_release)
        self.bind("<ButtonRelease>", self._on_key_release)
        self.bind("<MouseWheel>", self._on_mouse_wheel)
        self.bind("<Configure>", self._on_resize)
        
        # Syntax highlighting setup
        self.keywords = [
            "function", "let", "if", "else", "while", "return", "print",
            "true", "false", "int", "bool", "string"
        ]
        self._setup_highlighting()
        
        # Schedule initial line number update
        self.after(100, self._update_line_numbers)

    def _on_scroll(self, first, last):
        """Handle scroll events"""
        self.scrollbar.set(first, last)
        self._update_line_numbers()

    def _on_key_release(self, event=None):
        """Handle key release for line numbers and highlighting"""
        self._update_line_numbers()
        self._highlight_syntax()

    def _on_mouse_wheel(self, event):
        """Handle mouse wheel scrolling"""
        self.yview_scroll(int(-1*(event.delta/120)), "units")
        self._update_line_numbers()

    def _on_resize(self, event=None):
        """Handle window resize"""
        self._update_line_numbers()

    def _update_line_numbers(self):
        """Update line numbers display"""
        self.line_numbers.delete("all")
        try:
            first_line = int(self.index("@0,0").split(".")[0])
            last_line = int(self.index("@0,{}".format(self.winfo_height())).split(".")[0]) + 1
            total_lines = int(self.index("end-1c").split(".")[0])
            
            for i in range(first_line, min(last_line, total_lines + 1)):
                try:
                    d = self.dlineinfo(f"{i}.0")
                    if d is not None:
                        y = d[1]
                        self.line_numbers.create_text(
                            25, y, anchor=tk.N, text=str(i), 
                            fill="#858585", font=("Consolas", 11)
                        )
                except tk.TclError:
                    continue
        except tk.TclError:
            self.after(100, self._update_line_numbers)

    def _setup_highlighting(self):
        """Configure syntax highlighting tags"""
        self.tag_configure("keyword", foreground="#569cd6")
        self.tag_configure("type", foreground="#4ec9b0")
        self.tag_configure("number", foreground="#b5cea8")
        self.tag_configure("string", foreground="#ce9178")
        self.tag_configure("comment", foreground="#6a9955")
        self.tag_configure("function", foreground="#dcdcaa")

    def _highlight_syntax(self):
        """Apply syntax highlighting"""
        # Remove existing tags
        for tag in ["keyword", "type", "number", "string", "comment", "function"]:
            self.tag_remove(tag, "1.0", tk.END)
        
        try:
            content = self.get("1.0", tk.END)
            lines = content.split("\n")
            
            for line_num, line in enumerate(lines, 1):
                # Highlight comments
                if "//" in line:
                    comment_start = line.index("//")
                    start = f"{line_num}.{comment_start}"
                    end = f"{line_num}.end"
                    self.tag_add("comment", start, end)
                    line = line[:comment_start]
                
                words = line.split()
                current_col = 0
                for word in words:
                    start = f"{line_num}.{current_col}"
                    end = f"{line_num}.{current_col + len(word)}"
                    
                    if word in self.keywords:
                        if word in ["int", "bool", "string"]:
                            self.tag_add("type", start, end)
                        elif word in ["function"]:
                            self.tag_add("function", start, end)
                        else:
                            self.tag_add("keyword", start, end)
                    elif word.startswith('"') and word.endswith('"'):
                        self.tag_add("string", start, end)
                    elif word.isdigit():
                        self.tag_add("number", start, end)
                    
                    current_col += len(word) + 1
        except tk.TclError:
            pass