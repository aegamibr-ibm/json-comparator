"""
JSON Comparator GUI Application
Graphical interface for comparing and merging JSON files.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import os
from json_comparator import JSONComparator


class JSONComparatorGUI:
    """
    Main GUI application class for JSON comparison and merging.
    """
    
    def __init__(self, root):
        """
        Initialize the GUI application.
        
        Args:
            root: Tkinter root window
        """
        self.root = root
        self.root.title("JSON Comparator & Merger")
        self.root.geometry("900x700")
        self.root.resizable(True, True)
        
        # Initialize comparator
        self.comparator = JSONComparator()
        
        # File paths
        self.file1_path = tk.StringVar()
        self.file2_path = tk.StringVar()
        self.output_path = tk.StringVar()
        
        # Data storage
        self.file1_data = None
        self.file2_data = None
        self.merged_data = None
        self.comparison_results = None
        self.stats = None
        
        # Setup UI
        self.setup_ui()
    
    def setup_ui(self):
        """Create and layout all UI components."""
        # Main container with padding
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights for resizing
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="JSON Comparator & Merger", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # File 1 Selection
        row = 1
        ttk.Label(main_frame, text="File 1:", font=('Arial', 10, 'bold')).grid(
            row=row, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.file1_path, width=50).grid(
            row=row, column=1, sticky=(tk.W, tk.E), padx=5)
        ttk.Button(main_frame, text="Browse...", command=lambda: self.browse_file(1)).grid(
            row=row, column=2, padx=5)
        
        # File 2 Selection
        row += 1
        ttk.Label(main_frame, text="File 2:", font=('Arial', 10, 'bold')).grid(
            row=row, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.file2_path, width=50).grid(
            row=row, column=1, sticky=(tk.W, tk.E), padx=5)
        ttk.Button(main_frame, text="Browse...", command=lambda: self.browse_file(2)).grid(
            row=row, column=2, padx=5)
        
        # Output File Selection
        row += 1
        ttk.Label(main_frame, text="Output:", font=('Arial', 10, 'bold')).grid(
            row=row, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.output_path, width=50).grid(
            row=row, column=1, sticky=(tk.W, tk.E), padx=5)
        ttk.Button(main_frame, text="Browse...", command=self.browse_output).grid(
            row=row, column=2, padx=5)
        
        # Action Buttons Frame
        row += 1
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=row, column=0, columnspan=3, pady=20)
        
        ttk.Button(button_frame, text="Compare Files", command=self.compare_files,
                  style='Accent.TButton').pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Merge Files", command=self.merge_files,
                  style='Accent.TButton').pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Compare & Merge", command=self.compare_and_merge,
                  style='Accent.TButton').pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Clear", command=self.clear_all).pack(side=tk.LEFT, padx=5)
        
        # Results Frame
        row += 1
        results_label = ttk.Label(main_frame, text="Results:", font=('Arial', 12, 'bold'))
        results_label.grid(row=row, column=0, columnspan=3, sticky=tk.W, pady=(10, 5))
        
        # Results Text Area with Scrollbar
        row += 1
        self.results_text = scrolledtext.ScrolledText(main_frame, height=20, width=80,
                                                      wrap=tk.WORD, font=('Courier', 9))
        self.results_text.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        # Configure row weight for text area to expand
        main_frame.rowconfigure(row, weight=1)
        
        # Status Bar
        row += 1
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, 
                              relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
    
    def browse_file(self, file_number):
        """
        Open file dialog to select a JSON file.
        
        Args:
            file_number: 1 or 2 to indicate which file to select
        """
        filename = filedialog.askopenfilename(
            title=f"Select JSON File {file_number}",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        if filename:
            if file_number == 1:
                self.file1_path.set(filename)
            else:
                self.file2_path.set(filename)
            self.status_var.set(f"File {file_number} selected: {os.path.basename(filename)}")
    
    def browse_output(self):
        """Open file dialog to select output file location."""
        filename = filedialog.asksaveasfilename(
            title="Save Merged JSON As",
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        if filename:
            self.output_path.set(filename)
            self.status_var.set(f"Output file: {os.path.basename(filename)}")
    
    def load_files(self):
        """
        Load both JSON files and validate them.
        
        Returns:
            True if both files loaded successfully, False otherwise
        """
        if not self.file1_path.get() or not self.file2_path.get():
            messagebox.showerror("Error", "Please select both JSON files")
            return False
        
        try:
            self.status_var.set("Loading File 1...")
            self.root.update()
            self.file1_data = self.comparator.load_json_file(self.file1_path.get())
            
            self.status_var.set("Loading File 2...")
            self.root.update()
            self.file2_data = self.comparator.load_json_file(self.file2_path.get())
            
            self.status_var.set("Files loaded successfully")
            return True
            
        except FileNotFoundError as e:
            messagebox.showerror("File Not Found", str(e))
            self.status_var.set("Error: File not found")
            return False
        except Exception as e:
            messagebox.showerror("Error Loading Files", f"Error: {str(e)}")
            self.status_var.set("Error loading files")
            return False
    
    def compare_files(self):
        """Compare the two JSON files and display results."""
        if not self.load_files():
            return
        
        try:
            self.status_var.set("Comparing files...")
            self.root.update()
            
            self.comparison_results = self.comparator.compare_files(
                self.file1_data, self.file2_data
            )
            
            # Display results
            self.results_text.delete(1.0, tk.END)
            self.results_text.insert(tk.END, "COMPARISON RESULTS\n")
            self.results_text.insert(tk.END, "=" * 70 + "\n\n")
            
            self.results_text.insert(tk.END, f"Total records in File 1: {len(self.file1_data)}\n")
            self.results_text.insert(tk.END, f"Total records in File 2: {len(self.file2_data)}\n\n")
            
            self.results_text.insert(tk.END, f"Records only in File 1: {len(self.comparison_results['file1_unique'])}\n")
            self.results_text.insert(tk.END, f"Records only in File 2: {len(self.comparison_results['file2_unique'])}\n")
            self.results_text.insert(tk.END, f"Common records (duplicates): {len(self.comparison_results['common_records'])}\n\n")
            
            # Show samples
            if self.comparison_results['file1_unique']:
                self.results_text.insert(tk.END, "Sample unique records from File 1:\n")
                for i, record in enumerate(self.comparison_results['file1_unique'][:3], 1):
                    self.results_text.insert(tk.END, f"  {i}. {str(record)[:100]}...\n")
                self.results_text.insert(tk.END, "\n")
            
            if self.comparison_results['file2_unique']:
                self.results_text.insert(tk.END, "Sample unique records from File 2:\n")
                for i, record in enumerate(self.comparison_results['file2_unique'][:3], 1):
                    self.results_text.insert(tk.END, f"  {i}. {str(record)[:100]}...\n")
                self.results_text.insert(tk.END, "\n")
            
            self.status_var.set("Comparison completed successfully")
            
        except Exception as e:
            messagebox.showerror("Comparison Error", f"Error during comparison: {str(e)}")
            self.status_var.set("Error during comparison")
    
    def merge_files(self):
        """Merge the two JSON files and save the result."""
        if not self.load_files():
            return
        
        if not self.output_path.get():
            messagebox.showerror("Error", "Please specify an output file")
            return
        
        try:
            self.status_var.set("Merging files...")
            self.root.update()
            
            self.merged_data, self.stats = self.comparator.merge_files(
                self.file1_data, self.file2_data
            )
            
            # Save merged file
            self.status_var.set("Saving merged file...")
            self.root.update()
            self.comparator.save_json_file(self.merged_data, self.output_path.get())
            
            # Display results
            self.results_text.delete(1.0, tk.END)
            self.results_text.insert(tk.END, "MERGE RESULTS\n")
            self.results_text.insert(tk.END, "=" * 70 + "\n\n")
            
            self.results_text.insert(tk.END, f"Total records in File 1: {self.stats['file1_total']}\n")
            self.results_text.insert(tk.END, f"Total records in File 2: {self.stats['file2_total']}\n")
            self.results_text.insert(tk.END, f"Duplicates removed: {self.stats['duplicates_removed']}\n")
            self.results_text.insert(tk.END, f"Unique records in merged file: {self.stats['unique_records']}\n\n")
            
            self.results_text.insert(tk.END, f"Merged file saved to:\n{self.output_path.get()}\n")
            
            self.status_var.set("Merge completed successfully")
            messagebox.showinfo("Success", f"Files merged successfully!\n\nOutput: {self.output_path.get()}")
            
        except Exception as e:
            messagebox.showerror("Merge Error", f"Error during merge: {str(e)}")
            self.status_var.set("Error during merge")
    
    def compare_and_merge(self):
        """Perform both comparison and merge operations."""
        if not self.load_files():
            return
        
        if not self.output_path.get():
            messagebox.showerror("Error", "Please specify an output file")
            return
        
        try:
            # Compare
            self.status_var.set("Comparing files...")
            self.root.update()
            self.comparison_results = self.comparator.compare_files(
                self.file1_data, self.file2_data
            )
            
            # Merge
            self.status_var.set("Merging files...")
            self.root.update()
            self.merged_data, self.stats = self.comparator.merge_files(
                self.file1_data, self.file2_data
            )
            
            # Save merged file
            self.status_var.set("Saving merged file...")
            self.root.update()
            self.comparator.save_json_file(self.merged_data, self.output_path.get())
            
            # Generate and save report
            report = self.comparator.generate_report(self.comparison_results, self.stats)
            report_path = self.output_path.get().replace('.json', '_report.txt')
            self.comparator.save_report(report, report_path)
            
            # Display results
            self.results_text.delete(1.0, tk.END)
            self.results_text.insert(tk.END, report)
            
            self.status_var.set("Compare and merge completed successfully")
            messagebox.showinfo("Success", 
                              f"Operation completed successfully!\n\n"
                              f"Merged file: {self.output_path.get()}\n"
                              f"Report: {report_path}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error during operation: {str(e)}")
            self.status_var.set("Error during operation")
    
    def clear_all(self):
        """Clear all inputs and results."""
        self.file1_path.set("")
        self.file2_path.set("")
        self.output_path.set("")
        self.results_text.delete(1.0, tk.END)
        self.file1_data = None
        self.file2_data = None
        self.merged_data = None
        self.comparison_results = None
        self.stats = None
        self.status_var.set("Ready")


def main():
    """Main entry point for the GUI application."""
    root = tk.Tk()
    app = JSONComparatorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()

# Made with Bob
