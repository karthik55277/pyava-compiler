"""
pyava Compiler - GUI Application
Interactive graphical interface for compiling pyava code
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
from compiler import PyavaCompiler
from pathlib import Path


class PyavaCompilerGUI:
    """GUI for pyava Compiler"""
    
    def __init__(self, root):
        """Initialize the GUI"""
        self.root = root
        self.root.title("pyava Compiler IDE")
        self.root.geometry("1200x700")
        self.compiler = PyavaCompiler(verbose=False)
        
        # Configure style
        self.root.configure(bg="#f0f0f0")
        style = ttk.Style()
        style.theme_use("clam")
        
        # Create main layout
        self.create_widgets()
        
        # Show initial template
        self.show_template()
    
    def create_widgets(self):
        """Create GUI widgets"""
        
        # Main container
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Top menu bar
        self.create_menu_bar()
        
        # Toolbar with buttons
        toolbar = ttk.Frame(main_frame)
        toolbar.pack(fill=tk.X, pady=5)
        
        ttk.Button(toolbar, text="Compile", command=self.compile).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Clear", command=self.clear_all).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Save", command=self.save_file).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Load", command=self.load_file).pack(side=tk.LEFT, padx=2)
        
        ttk.Separator(toolbar, orient=tk.VERTICAL).pack(side=tk.LEFT, padx=5, fill=tk.Y)
        
        ttk.Label(toolbar, text="Examples:").pack(side=tk.LEFT, padx=5)
        example_combo = ttk.Combobox(
            toolbar, 
            values=[
                "Example 1: Arithmetic",
                "Example 2: If-Else",
                "Example 3: While Loop",
                "Example 4: For Loop",
                "Example 5: Functions",
                "Example 6: Python-Style",
                "Example 7: Floats",
                "Example 8: Expressions"
            ],
            state="readonly",
            width=20
        )
        example_combo.set("Example 1: Arithmetic")
        example_combo.pack(side=tk.LEFT, padx=5)
        example_combo.bind("<<ComboboxSelected>>", 
                          lambda e: self.load_example(example_combo.current() + 1))
        
        # Paned window for code and output
        paned = ttk.PanedWindow(main_frame, orient=tk.HORIZONTAL)
        paned.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Left side - Code editor
        left_frame = ttk.Frame(paned)
        paned.add(left_frame, weight=1)
        
        ttk.Label(left_frame, text="pyava Source Code:", font=("Arial", 10, "bold")).pack(fill=tk.X)
        
        self.code_editor = scrolledtext.ScrolledText(
            left_frame,
            wrap=tk.WORD,
            font=("Courier New", 10),
            bg="white",
            fg="black"
        )
        self.code_editor.pack(fill=tk.BOTH, expand=True)
        
        # Configure syntax highlighting tags (basic)
        self.code_editor.tag_config("keyword", foreground="#0066cc")
        self.code_editor.tag_config("comment", foreground="#008000")
        self.code_editor.tag_config("number", foreground="#cc0000")
        
        # Right side - Output
        right_frame = ttk.Frame(paned)
        paned.add(right_frame, weight=1)
        
        # Notebook for tabs
        notebook = ttk.Notebook(right_frame)
        notebook.pack(fill=tk.BOTH, expand=True)
        
        # Output tab
        output_frame = ttk.Frame(notebook)
        notebook.add(output_frame, text="Intermediate Code")
        
        ttk.Label(output_frame, text="Generated 3-Address Code:", font=("Arial", 10, "bold")).pack(fill=tk.X)
        
        self.output_text = scrolledtext.ScrolledText(
            output_frame,
            wrap=tk.WORD,
            font=("Courier New", 9),
            bg="#f5f5f5",
            fg="black",
            state=tk.DISABLED
        )
        self.output_text.pack(fill=tk.BOTH, expand=True)
        
        # Status tab
        status_frame = ttk.Frame(notebook)
        notebook.add(status_frame, text="Compilation Status")
        
        ttk.Label(status_frame, text="Compiler Messages:", font=("Arial", 10, "bold")).pack(fill=tk.X)
        
        self.status_text = scrolledtext.ScrolledText(
            status_frame,
            wrap=tk.WORD,
            font=("Courier New", 9),
            bg="white",
            fg="black",
            state=tk.DISABLED
        )
        self.status_text.pack(fill=tk.BOTH, expand=True)
        
        # Configure status colors
        self.status_text.tag_config("error", foreground="#cc0000")
        self.status_text.tag_config("success", foreground="#008000")
        self.status_text.tag_config("info", foreground="#0066cc")
        
        # Bottom status bar
        status_bar = ttk.Frame(main_frame)
        status_bar.pack(fill=tk.X, side=tk.BOTTOM)
        
        self.status_label = ttk.Label(
            status_bar,
            text="Ready",
            relief=tk.SUNKEN,
            anchor=tk.W
        )
        self.status_label.pack(fill=tk.X, side=tk.LEFT, expand=True)
        
        self.stats_label = ttk.Label(
            status_bar,
            text="",
            relief=tk.SUNKEN,
            anchor=tk.E
        )
        self.stats_label.pack(fill=tk.X, side=tk.RIGHT)
    
    def create_menu_bar(self):
        """Create menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="New", command=self.clear_all)
        file_menu.add_command(label="Open", command=self.load_file)
        file_menu.add_command(label="Save", command=self.save_file)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # Compile menu
        compile_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Compile", menu=compile_menu)
        compile_menu.add_command(label="Compile (Ctrl+Enter)", command=self.compile)
        
        # Examples menu
        examples_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Examples", menu=examples_menu)
        for i in range(1, 9):
            examples_menu.add_command(
                label=f"Example {i}",
                command=lambda x=i: self.load_example(x)
            )
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)
        help_menu.add_command(label="Language Guide", command=self.show_guide)
        
        # Bind keyboard shortcut
        self.root.bind("<Control-Return>", lambda e: self.compile())
    
    def compile(self):
        """Compile the code in the editor"""
        source_code = self.code_editor.get("1.0", tk.END)
        
        if not source_code.strip():
            messagebox.showwarning("Empty Code", "Please enter some pyava code to compile")
            return
        
        # Update status
        self.update_status("info", "Compiling...")
        
        # Compile
        result = self.compiler.compile(source_code)
        
        # Clear output
        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete("1.0", tk.END)
        
        self.status_text.config(state=tk.NORMAL)
        self.status_text.delete("1.0", tk.END)
        
        # Display results
        if result.success:
            # Show intermediate code
            for i, instr in enumerate(result.intermediate_code, 1):
                self.output_text.insert(tk.END, f"{i:3d}: {str(instr)}\n")
            
            # Status message
            self.status_text.insert(tk.END, "SUCCESS: Compilation completed!\n", "success")
            self.status_text.insert(tk.END, f"Generated {len(result.intermediate_code)} instructions\n", "info")
            
            self.stats_label.config(
                text=f"Instructions: {len(result.intermediate_code)}"
            )
            self.update_status("success", f"Compilation successful! {len(result.intermediate_code)} instructions generated")
        else:
            # Show errors
            self.status_text.insert(tk.END, "COMPILATION FAILED\n\n", "error")
            self.status_text.insert(tk.END, "Errors:\n", "error")
            
            for error in result.errors:
                self.status_text.insert(tk.END, f"  â€¢ {error}\n", "error")
            
            self.update_status("error", f"Compilation failed: {len(result.errors)} error(s)")
        
        self.output_text.config(state=tk.DISABLED)
        self.status_text.config(state=tk.DISABLED)
    
    def show_template(self):
        """Show initial template"""
        template = """// pyava Compiler - Start typing your code here!
// Examples:

// Variables and printing
int x = 10;
int y = 20;
print(x + y);

// Uncomment below to try other features:

// If-else statement
// if (x > 5) {
//     print(100);
// } else {
//     print(0);
// }

// While loop
// int counter = 0;
// while (counter < 5) {
//     print(counter);
//     counter = counter + 1;
// }

// Function definition
// def add(a, b) {
//     return a + b;
// }
// print(add(5, 3));

// Python-style untyped variables
// a = 10;
// b = 20;
// print(a + b);
"""
        self.code_editor.delete("1.0", tk.END)
        self.code_editor.insert("1.0", template)
        
        self.status_text.config(state=tk.NORMAL)
        self.status_text.delete("1.0", tk.END)
        self.status_text.insert(tk.END, "Ready! Type your pyava code and press Ctrl+Enter or click Compile to run it.\n", "info")
        self.status_text.insert(tk.END, "\nYou can also load examples from the Examples dropdown.\n", "info")
        self.status_text.config(state=tk.DISABLED)
        
        self.update_status("info", "Ready - Type your pyava code")
        self.syntax_highlight()
    
    def clear_all(self):
        """Clear code editor and output"""
        self.show_template()
        
        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete("1.0", tk.END)
        self.output_text.config(state=tk.DISABLED)
        
        self.stats_label.config(text="")
    
    def load_example(self, example_num):
        """Load an example file"""
        try:
            examples_dir = Path(__file__).parent / "examples"
            
            # Find the example file
            example_files = list(examples_dir.glob(f"example{example_num}_*.pjava"))
            
            if not example_files:
                messagebox.showerror("Error", f"Example {example_num} not found in {examples_dir}")
                return
            
            with open(example_files[0], "r") as f:
                code = f.read()
            
            self.code_editor.delete("1.0", tk.END)
            self.code_editor.insert("1.0", code)
            
            self.update_status("info", f"Loaded {example_files[0].name}")
            
            # Clear output
            self.output_text.config(state=tk.NORMAL)
            self.output_text.delete("1.0", tk.END)
            self.output_text.config(state=tk.DISABLED)
            
            self.status_text.config(state=tk.NORMAL)
            self.status_text.delete("1.0", tk.END)
            self.status_text.config(state=tk.DISABLED)
            
            self.syntax_highlight()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load example: {str(e)}")
    
    def save_file(self):
        """Save code to file"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".pjava",
            filetypes=[("pyava files", "*.pjava"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, "w") as f:
                    f.write(self.code_editor.get("1.0", tk.END))
                self.update_status("success", f"Saved to {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save: {e}")
    
    def load_file(self):
        """Load code from file"""
        filename = filedialog.askopenfilename(
            filetypes=[("pyava files", "*.pjava"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, "r") as f:
                    code = f.read()
                
                self.code_editor.delete("1.0", tk.END)
                self.code_editor.insert("1.0", code)
                self.update_status("success", f"Loaded {filename}")
                self.syntax_highlight()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load: {e}")
    
    def syntax_highlight(self):
        """Basic syntax highlighting"""
        keywords = ["int", "float", "string", "if", "else", "while", "for", "def", "return", "print"]
        
        try:
            # Remove all tags
            for tag in ["keyword", "comment", "number"]:
                self.code_editor.tag_remove(tag, "1.0", tk.END)
            
            # Highlight comments
            start_idx = "1.0"
            while True:
                idx = self.code_editor.search(r"//", start_idx, tk.END, regexp=True)
                if not idx:
                    break
                line_end = self.code_editor.index(f"{idx} lineend")
                self.code_editor.tag_add("comment", idx, line_end)
                start_idx = f"{idx}+1c"
            
            # Highlight keywords
            for keyword in keywords:
                start_idx = "1.0"
                while True:
                    idx = self.code_editor.search(f"\\b{keyword}\\b", start_idx, tk.END, regexp=True)
                    if not idx:
                        break
                    end_idx = f"{idx}+{len(keyword)}c"
                    self.code_editor.tag_add("keyword", idx, end_idx)
                    start_idx = end_idx
            
            # Highlight numbers
            start_idx = "1.0"
            while True:
                idx = self.code_editor.search(r"[0-9]+\.?[0-9]*", start_idx, tk.END, regexp=True)
                if not idx:
                    break
                end_idx = self.code_editor.search(r"[^0-9.]", idx, tk.END, regexp=True)
                if not end_idx:
                    end_idx = tk.END
                self.code_editor.tag_add("number", idx, end_idx)
                start_idx = end_idx
        except:
            pass  # Silently ignore highlighting errors
    
    def update_status(self, status_type, message):
        """Update status bar"""
        colors = {
            "success": "#008000",
            "error": "#cc0000",
            "info": "#0066cc"
        }
        
        self.status_label.config(text=message, foreground=colors.get(status_type, "black"))
    
    def show_about(self):
        """Show about dialog"""
        messagebox.showinfo(
            "About pyava Compiler",
            "pyava Compiler v1.0\n\n"
            "A hybrid Python/Java compiler with full support for:\n"
            "â€¢ Lexical Analysis\n"
            "â€¢ Parsing\n"
            "â€¢ Semantic Analysis\n"
            "â€¢ Intermediate Code Generation\n\n"
            "Press Ctrl+Enter to compile\n"
            "Use Ctrl+D in terminal mode to compile"
        )
    
    def show_guide(self):
        """Show language guide"""
        guide = """
pyava Language Quick Reference

VARIABLES:
  int a = 5;         // Java-style typed
  x = 10;            // Python-style untyped

DATA TYPES:
  int, float, string

OPERATORS:
  Arithmetic: + - * / %
  Comparison: == != < <= > >=
  Assignment: =

CONTROL STRUCTURES:
  if (condition) { ... } else { ... }
  while (condition) { ... }
  for (init; cond; update) { ... }

FUNCTIONS:
  def add(a, b) {
      return a + b;
  }

BUILT-IN:
  print(value);

EXAMPLES:
  // Simple
  int x = 10;
  print(x);

  // Loop
  for (int i = 0; i < 5; i = i + 1) {
      print(i);
  }

  // Function
  def square(x) {
      return x * x;
  }
  print(square(5));
"""
        messagebox.showinfo("Language Guide", guide)


def main():
    """Main entry point"""
    root = tk.Tk()
    gui = PyavaCompilerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()

