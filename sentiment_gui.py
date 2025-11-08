"""
Sentiment Analysis Tool - GUI Application
A user-friendly graphical interface for sentiment analysis
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
from sentiment_analyzer import SentimentAnalyzer
import threading


class SentimentAnalysisGUI:
    """GUI application for sentiment analysis"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Sentiment Analysis Tool")
        self.root.geometry("900x700")
        self.root.resizable(True, True)
        
        # Initialize analyzer
        self.analyzer = None
        self.use_transformer = tk.BooleanVar(value=False)
        
        # Style configuration
        style = ttk.Style()
        style.theme_use('clam')
        
        # Create GUI components
        self.create_widgets()
        
        # Initialize analyzer in background
        self.init_analyzer()
    
    def create_widgets(self):
        """Create all GUI widgets"""
        
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        
        # Title
        title_label = ttk.Label(
            main_frame,
            text="Sentiment Analysis Tool",
            font=('Arial', 20, 'bold')
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=10)
        
        # Input section
        input_frame = ttk.LabelFrame(main_frame, text="Input Text", padding="10")
        input_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        main_frame.rowconfigure(1, weight=2)
        
        self.text_input = scrolledtext.ScrolledText(
            input_frame,
            wrap=tk.WORD,
            width=80,
            height=10,
            font=('Arial', 11)
        )
        self.text_input.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        input_frame.columnconfigure(0, weight=1)
        input_frame.rowconfigure(0, weight=1)
        
        # Add placeholder text
        placeholder = "Enter your text here for sentiment analysis...\n\nExamples:\n- I love this product!\n- This is terrible.\n- It's okay, nothing special."
        self.text_input.insert('1.0', placeholder)
        self.text_input.config(fg='grey')
        self.text_input.bind('<FocusIn>', self.on_input_focus)
        self.text_input.bind('<FocusOut>', self.on_input_focusout)
        
        # Options section
        options_frame = ttk.LabelFrame(main_frame, text="Options", padding="10")
        options_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        # Method selection
        ttk.Label(options_frame, text="Analysis Methods:").grid(row=0, column=0, sticky=tk.W, padx=5)
        
        self.vader_var = tk.BooleanVar(value=True)
        self.textblob_var = tk.BooleanVar(value=True)
        
        ttk.Checkbutton(options_frame, text="VADER", variable=self.vader_var).grid(row=0, column=1, padx=5)
        ttk.Checkbutton(options_frame, text="TextBlob", variable=self.textblob_var).grid(row=0, column=2, padx=5)
        ttk.Checkbutton(
            options_frame,
            text="Transformer (Slower, More Accurate)",
            variable=self.use_transformer,
            command=self.on_transformer_toggle
        ).grid(row=0, column=3, padx=5)
        
        # Analyze button
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=10)
        
        self.analyze_button = ttk.Button(
            button_frame,
            text="Analyze Sentiment",
            command=self.analyze_text,
            style='Accent.TButton'
        )
        self.analyze_button.grid(row=0, column=0, padx=5)
        
        clear_button = ttk.Button(
            button_frame,
            text="Clear All",
            command=self.clear_all
        )
        clear_button.grid(row=0, column=1, padx=5)
        
        # Results section
        results_frame = ttk.LabelFrame(main_frame, text="Results", padding="10")
        results_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        main_frame.rowconfigure(4, weight=3)
        
        self.results_text = scrolledtext.ScrolledText(
            results_frame,
            wrap=tk.WORD,
            width=80,
            height=15,
            font=('Courier', 10),
            state='disabled'
        )
        self.results_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
        
        # Configure text tags for colored output
        self.results_text.tag_configure('positive', foreground='green', font=('Courier', 10, 'bold'))
        self.results_text.tag_configure('negative', foreground='red', font=('Courier', 10, 'bold'))
        self.results_text.tag_configure('neutral', foreground='orange', font=('Courier', 10, 'bold'))
        self.results_text.tag_configure('header', font=('Courier', 11, 'bold'))
        self.results_text.tag_configure('method', foreground='blue', font=('Courier', 10, 'bold'))
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        # Make frames expandable
        main_frame.columnconfigure(0, weight=1)
    
    def on_input_focus(self, event):
        """Handle focus in event for input text"""
        if self.text_input.get('1.0', tk.END).strip().startswith('Enter your text here'):
            self.text_input.delete('1.0', tk.END)
            self.text_input.config(fg='black')
    
    def on_input_focusout(self, event):
        """Handle focus out event for input text"""
        if not self.text_input.get('1.0', tk.END).strip():
            placeholder = "Enter your text here for sentiment analysis...\n\nExamples:\n- I love this product!\n- This is terrible.\n- It's okay, nothing special."
            self.text_input.insert('1.0', placeholder)
            self.text_input.config(fg='grey')
    
    def init_analyzer(self):
        """Initialize the sentiment analyzer in a background thread"""
        self.status_var.set("Initializing analyzer...")
        self.analyze_button.config(state='disabled')
        
        def init_thread():
            self.analyzer = SentimentAnalyzer(use_transformer=False)
            self.root.after(0, self.on_analyzer_ready)
        
        thread = threading.Thread(target=init_thread, daemon=True)
        thread.start()
    
    def on_analyzer_ready(self):
        """Called when analyzer is ready"""
        self.status_var.set("Ready")
        self.analyze_button.config(state='normal')
    
    def on_transformer_toggle(self):
        """Handle transformer checkbox toggle"""
        if self.use_transformer.get():
            response = messagebox.askyesno(
                "Load Transformer Model",
                "Loading the transformer model will take some time and requires more memory.\n\nDo you want to continue?"
            )
            if response:
                self.load_transformer()
            else:
                self.use_transformer.set(False)
        else:
            if self.analyzer:
                self.analyzer.use_transformer = False
                self.analyzer.transformer_analyzer = None
    
    def load_transformer(self):
        """Load transformer model in background"""
        self.status_var.set("Loading transformer model...")
        self.analyze_button.config(state='disabled')
        
        def load_thread():
            try:
                from transformers import pipeline
                self.analyzer.transformer_analyzer = pipeline(
                    "sentiment-analysis",
                    model="distilbert-base-uncased-finetuned-sst-2-english"
                )
                self.analyzer.use_transformer = True
                self.root.after(0, lambda: self.on_transformer_loaded(True))
            except Exception as e:
                self.root.after(0, lambda: self.on_transformer_loaded(False, str(e)))
        
        thread = threading.Thread(target=load_thread, daemon=True)
        thread.start()
    
    def on_transformer_loaded(self, success, error=None):
        """Called when transformer loading completes"""
        self.analyze_button.config(state='normal')
        if success:
            self.status_var.set("Transformer model loaded successfully")
            messagebox.showinfo("Success", "Transformer model loaded successfully!")
        else:
            self.status_var.set("Failed to load transformer model")
            messagebox.showerror("Error", f"Failed to load transformer model:\n{error}")
            self.use_transformer.set(False)
    
    def analyze_text(self):
        """Analyze the input text"""
        # Get input text
        text = self.text_input.get('1.0', tk.END).strip()
        
        # Check if text is empty or placeholder
        if not text or text.startswith('Enter your text here'):
            messagebox.showwarning("No Input", "Please enter some text to analyze.")
            return
        
        # Check if at least one method is selected
        if not (self.vader_var.get() or self.textblob_var.get() or self.use_transformer.get()):
            messagebox.showwarning("No Method Selected", "Please select at least one analysis method.")
            return
        
        # Disable button during analysis
        self.analyze_button.config(state='disabled')
        self.status_var.set("Analyzing...")
        
        # Run analysis in background thread
        def analyze_thread():
            try:
                methods = []
                if self.vader_var.get():
                    methods.append('vader')
                if self.textblob_var.get():
                    methods.append('textblob')
                if self.use_transformer.get():
                    methods.append('transformer')
                
                results = self.analyzer.analyze(text, methods=methods)
                self.root.after(0, lambda: self.display_results(results))
            except Exception as e:
                self.root.after(0, lambda: self.on_analysis_error(str(e)))
        
        thread = threading.Thread(target=analyze_thread, daemon=True)
        thread.start()
    
    def display_results(self, results):
        """Display analysis results"""
        # Enable text widget for editing
        self.results_text.config(state='normal')
        self.results_text.delete('1.0', tk.END)
        
        # Display header
        self.results_text.insert(tk.END, "=" * 80 + "\n", 'header')
        self.results_text.insert(tk.END, "SENTIMENT ANALYSIS RESULTS\n", 'header')
        self.results_text.insert(tk.END, "=" * 80 + "\n\n", 'header')
        
        # Display results for each method
        for method, result in results.items():
            if method == 'consensus':
                self.results_text.insert(tk.END, "\n" + "-" * 80 + "\n", 'header')
                self.results_text.insert(tk.END, "CONSENSUS\n", 'header')
                self.results_text.insert(tk.END, "-" * 80 + "\n", 'header')
                
                sentiment = result['sentiment']
                self.results_text.insert(tk.END, f"Overall Sentiment: ")
                self.results_text.insert(tk.END, f"{sentiment}\n", sentiment.lower())
                self.results_text.insert(tk.END, f"Confidence: {result['confidence']:.2%}\n")
                self.results_text.insert(tk.END, f"Agreement: {result['agreement']:.2%}\n")
            else:
                self.results_text.insert(tk.END, f"\n{result['method']}\n", 'method')
                self.results_text.insert(tk.END, "-" * 40 + "\n")
                
                sentiment = result['sentiment']
                self.results_text.insert(tk.END, f"Sentiment: ")
                self.results_text.insert(tk.END, f"{sentiment}\n", sentiment.lower())
                
                if 'scores' in result:
                    self.results_text.insert(tk.END, f"Scores: {result['scores']}\n")
                if 'polarity' in result:
                    self.results_text.insert(tk.END, f"Polarity: {result['polarity']:.3f}\n")
                    self.results_text.insert(tk.END, f"Subjectivity: {result['subjectivity']:.3f}\n")
                if 'confidence' in result:
                    self.results_text.insert(tk.END, f"Confidence: {result['confidence']:.2%}\n")
        
        # Disable text widget
        self.results_text.config(state='disabled')
        
        # Update status
        self.status_var.set("Analysis complete")
        self.analyze_button.config(state='normal')
    
    def on_analysis_error(self, error):
        """Handle analysis error"""
        self.status_var.set("Error during analysis")
        self.analyze_button.config(state='normal')
        messagebox.showerror("Analysis Error", f"An error occurred during analysis:\n{error}")
    
    def clear_all(self):
        """Clear all input and results"""
        self.text_input.delete('1.0', tk.END)
        placeholder = "Enter your text here for sentiment analysis...\n\nExamples:\n- I love this product!\n- This is terrible.\n- It's okay, nothing special."
        self.text_input.insert('1.0', placeholder)
        self.text_input.config(fg='grey')
        
        self.results_text.config(state='normal')
        self.results_text.delete('1.0', tk.END)
        self.results_text.config(state='disabled')
        
        self.status_var.set("Ready")


def main():
    """Run the GUI application"""
    root = tk.Tk()
    app = SentimentAnalysisGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
