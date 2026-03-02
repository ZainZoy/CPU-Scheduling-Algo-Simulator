# CPU Scheduling Simulator - Main Application GUI
# Authors: Zain Zoy (271057018), Aman Ali (271060136)
# Session: Fall 2025, Section: C

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from config import COLORS, toggle_theme, get_current_theme
from process import AppState
from scheduler_logic import SchedulerLogic
from gantt_chart import GanttChartWindow

class CPUSchedulingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🖥️ CPU Scheduling Simulator - Educational Platform by Aman Ali Butt and Zain Zoy")
        self.root.geometry("1000x700")
        self.root.minsize(800, 600)
        
        try:
            self.root.iconbitmap(default='')
        except:
            pass
        
        self.configure_styles()
        
        self.current_frame = None
        self.editing_pid = None
        self.current_timeline = []
        self.current_algorithm = ""
        
        self.root.bind('<F11>', self.toggle_fullscreen)
        self.root.bind('<Control-t>', lambda e: self.toggle_theme_and_refresh())
        self.root.bind('<Escape>', lambda e: self.root.attributes('-fullscreen', False))
        
        self.show_landing_page()
    
    def configure_styles(self):
        style = ttk.Style()
        
        style.configure('.', background=COLORS['background'])
        
        # Frame styles
        style.configure('Card.TFrame', background=COLORS['card_bg'], relief='solid', borderwidth=1)
        style.configure('Header.TFrame', background=COLORS['accent_blue'])
        
        # Label styles
        style.configure('Header.TLabel', background=COLORS['background'], foreground=COLORS['text_primary'],
                       font=('Arial', 24, 'bold'))
        style.configure('Subheader.TLabel', background=COLORS['background'], foreground=COLORS['text_secondary'],
                       font=('Arial', 11, 'italic'))
        style.configure('Title.TLabel', background=COLORS['card_bg'], foreground=COLORS['text_primary'],
                       font=('Arial', 11, 'bold'))
        style.configure('Normal.TLabel', background=COLORS['card_bg'], foreground=COLORS['text_primary'])
        style.configure('Secondary.TLabel', background=COLORS['card_bg'], foreground=COLORS['text_secondary'])
        

        style.configure('Accent.TButton', background=COLORS['accent_blue'], foreground='#000000',
                       font=('Arial', 10, 'bold'), focuscolor='none')
        style.map('Accent.TButton',
                 background=[('active', COLORS['accent_blue']), ('pressed', COLORS['accent_blue'])],
                 foreground=[('active', '#000000'), ('pressed', '#000000')])
        
        style.configure('Success.TButton', background=COLORS['success'], foreground='#000000',
                       font=('Arial', 12, 'bold'), focuscolor='none')
        style.map('Success.TButton',
                 background=[('active', COLORS['success']), ('pressed', COLORS['success'])],
                 foreground=[('active', '#000000'), ('pressed', '#000000')])
        
        style.configure('Purple.TButton', background=COLORS['accent_purple'], foreground='#000000',
                       font=('Arial', 12, 'bold'), focuscolor='none')
        style.map('Purple.TButton',
                 background=[('active', COLORS['accent_purple']), ('pressed', COLORS['accent_purple'])],
                 foreground=[('active', '#000000'), ('pressed', '#000000')])
        
        style.configure('Red.TButton', background=COLORS['accent_red'], foreground='#000000',
                       font=('Arial', 10, 'bold'), focuscolor='none')
        style.map('Red.TButton',
                 background=[('active', COLORS['accent_red']), ('pressed', COLORS['accent_red'])],
                 foreground=[('active', '#000000'), ('pressed', '#000000')])
        
        style.configure('Orange.TButton', background=COLORS['accent_orange'], foreground='#000000',
                       font=('Arial', 10, 'bold'), focuscolor='none')
        style.map('Orange.TButton',
                 background=[('active', COLORS['accent_orange']), ('pressed', COLORS['accent_orange'])],
                 foreground=[('active', '#000000'), ('pressed', '#000000')])
        
        style.configure('Border.TButton', background=COLORS['border'], foreground='#000000',
                       font=('Arial', 10, 'bold'), focuscolor='none')
        style.map('Border.TButton',
                 background=[('active', COLORS['border']), ('pressed', COLORS['border'])],
                 foreground=[('active', '#000000'), ('pressed', '#000000')])
        

        style.configure('Custom.TEntry', 
                       fieldbackground=COLORS['entry_bg'],
                       foreground=COLORS['entry_fg'],
                       insertcolor=COLORS['entry_fg'])
        
        # Theme toggle button style
        style.configure('Theme.TButton', background=COLORS['accent_yellow'], foreground='#000000',
                       font=('Arial', 10, 'bold'), focuscolor='none')
        style.map('Theme.TButton',
                 background=[('active', COLORS['accent_yellow']), ('pressed', COLORS['accent_yellow'])],
                 foreground=[('active', '#000000'), ('pressed', '#000000')])
    
    def toggle_fullscreen(self, event=None):
        """Toggle fullscreen mode"""
        current_state = self.root.attributes('-fullscreen')
        self.root.attributes('-fullscreen', not current_state)
        return "break"
    
    def toggle_theme_and_refresh(self):
        """Toggle theme and refresh the entire UI"""
        new_theme = toggle_theme()
        self.configure_styles()
        
        # Store current state
        current_algo = self.current_algorithm
        
        # Refresh the current page
        if hasattr(self, 'current_frame') and self.current_frame:
            if current_algo:
                self.show_algorithm_page(current_algo)
            else:
                self.show_landing_page()
        
        # Show theme change notification
        theme_name = "🌙 Dark Mode" if new_theme == "dark" else "☀️ Light Mode"
        messagebox.showinfo("Theme Changed", f"Switched to {theme_name}!\n\nKeyboard shortcuts:\n• F11: Toggle Fullscreen\n• Ctrl+T: Toggle Theme\n• Esc: Exit Fullscreen")
    
    def toggle_window_fullscreen(self, window):
        """Toggle fullscreen for a specific window"""
        current_state = window.attributes('-fullscreen')
        window.attributes('-fullscreen', not current_state)
    
    def clear_frame(self):
        if self.current_frame:
            self.current_frame.destroy()
    
    def show_landing_page(self):
        self.clear_frame()
        self.current_frame = ttk.Frame(self.root, style='Card.TFrame')
        self.current_frame.pack(fill='both', expand=True)
        
        # Header with theme toggle
        header_frame = ttk.Frame(self.current_frame, style='Card.TFrame')
        header_frame.pack(pady=20, fill='x')
        
        # Theme toggle button (top right)
        theme_frame = ttk.Frame(header_frame, style='Card.TFrame')
        theme_frame.pack(side='right', padx=20)
        
        current_theme_name = "🌙 Dark" if get_current_theme() == "dark" else "☀️ Light"
        theme_btn = ttk.Button(theme_frame, text=f"{current_theme_name} Mode", 
                              style='Theme.TButton', command=self.toggle_theme_and_refresh)
        theme_btn.pack(side='top')
        
        ttk.Label(theme_frame, text="Ctrl+T", font=('Arial', 8), 
                 style='Secondary.TLabel').pack()
        
        # Main title
        title_frame = ttk.Frame(header_frame, style='Card.TFrame')
        title_frame.pack(side='left', expand=True)
        
        ttk.Label(title_frame, text="🖥️ CPU SCHEDULING SIMULATOR", 
                 style='Header.TLabel').pack()
        
        ttk.Label(title_frame, text="Educational Platform by Aman Ali Butt and Zain Zoy", 
                 style='Subheader.TLabel').pack(pady=5)
        
        ttk.Label(title_frame, text="✨ Visualize and Compare CPU Scheduling Algorithms ✨", 
                 font=('Arial', 12), foreground=COLORS['text_primary'],
                 background=COLORS['background']).pack()
        
        # Algorithm cards
        cards_frame = ttk.Frame(self.current_frame, style='Card.TFrame')
        cards_frame.pack(pady=20)
        
        algorithms = [
            ("FCFS", "📋 First Come First Serve", "• Non-preemptive\n• Simple queue-based\n• Easy to implement\n• No starvation", 'Accent.TButton'),
            ("SJF", "⚡ Shortest Job First", "• Non-preemptive\n• Optimal waiting time\n• Requires burst time knowledge\n• May cause starvation", 'Success.TButton'),
            ("SRTF", "🔄 Shortest Remaining Time", "• Preemptive SJF\n• Better response time\n• More context switches\n• Optimal for response time", 'Orange.TButton'),
            ("PRIORITY", "🎯 Priority Scheduling", "• Non-preemptive\n• Priority-based selection\n• Can cause starvation\n• Real-world applicable", 'Purple.TButton'),
            ("ROUND ROBIN", "🔁 Round Robin", "• Preemptive with time quantum\n• Fair CPU sharing\n• Good response time\n• No starvation", 'Red.TButton')
        ]
        
        for i, (name, desc, features, button_style) in enumerate(algorithms):
            row = i // 3
            col = i % 3
            
            card = ttk.Frame(cards_frame, style='Card.TFrame', relief='solid', borderwidth=1)
            card.grid(row=row, column=col, padx=10, pady=10, sticky='nsew')
            
            ttk.Label(card, text=name, font=('Arial', 14, 'bold'), 
                     foreground=self.get_algorithm_color(name), 
                     background=COLORS['card_bg']).pack(pady=(10, 5))
            
            ttk.Label(card, text=desc, font=('Arial', 10), 
                     style='Normal.TLabel').pack()
            
            ttk.Label(card, text=features, font=('Arial', 9), 
                     style='Secondary.TLabel', justify='left').pack(pady=5)
            
            ttk.Button(card, text="SELECT", style=button_style,
                      command=lambda n=name: self.show_algorithm_page(n)).pack(pady=10)
        
        # Enhanced Footer
        footer_frame = ttk.Frame(self.current_frame, style='Card.TFrame')
        footer_frame.pack(side='bottom', fill='x', pady=10)
        
        # Tips and shortcuts
        tips_frame = ttk.Frame(footer_frame, style='Card.TFrame')
        tips_frame.pack(pady=5)
        
        ttk.Label(tips_frame, text="💡 Pro Tips:", font=('Arial', 10, 'bold'),
                 foreground=COLORS['accent_blue'], background=COLORS['background']).pack()
        
        ttk.Label(tips_frame, text="• Processes are shared across all algorithms - add once, compare everywhere!", 
                 font=('Arial', 9), foreground=COLORS['text_secondary'],
                 background=COLORS['background']).pack()
        
        ttk.Label(tips_frame, text="• Use F11 for fullscreen, Ctrl+T to toggle theme, Esc to exit fullscreen", 
                 font=('Arial', 9), foreground=COLORS['text_secondary'],
                 background=COLORS['background']).pack()
        
        # Credits
        ttk.Label(footer_frame, text="🎓 Educational Platform by Aman Ali Butt and Zain Zoy", 
                 font=('Arial', 9, 'italic'), foreground=COLORS['text_secondary'],
                 background=COLORS['background']).pack(pady=(10,0))
    
    def get_algorithm_color(self, algorithm_name):
        colors = {
            'FCFS': COLORS['accent_blue'],
            'SJF': COLORS['accent_green'],
            'SRTF': COLORS['accent_orange'],
            'PRIORITY': COLORS['accent_purple'],
            'ROUND ROBIN': COLORS['accent_yellow']
        }
        return colors.get(algorithm_name, COLORS['text_primary'])   
 
    def show_algorithm_page(self, algorithm_name):
        self.clear_frame()
        
        self.current_frame = ttk.Frame(self.root, style='Card.TFrame')
        self.current_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Enhanced Header
        header_frame = ttk.Frame(self.current_frame, style='Card.TFrame')
        header_frame.pack(fill='x', pady=10)
        
        # Algorithm title with icon
        algo_icons = {
            'FCFS': '📋', 'SJF': '⚡', 'SRTF': '🔄', 
            'PRIORITY': '🎯', 'ROUND ROBIN': '🔁'
        }
        icon = algo_icons.get(algorithm_name, '🖥️')
        
        ttk.Label(header_frame, text=f"{icon} {algorithm_name}", font=('Arial', 16, 'bold'),
                 foreground=COLORS['accent_blue'], background=COLORS['background']).pack(side='left')
        
        # Right side buttons
        button_frame = ttk.Frame(header_frame, style='Card.TFrame')
        button_frame.pack(side='right')
        
        # Theme toggle
        current_theme_name = "🌙" if get_current_theme() == "dark" else "☀️"
        ttk.Button(button_frame, text=current_theme_name, style='Theme.TButton',
                  command=self.toggle_theme_and_refresh).pack(side='right', padx=5)
        
        ttk.Button(button_frame, text="🏠 Home", style='Accent.TButton',
                  command=self.show_landing_page).pack(side='right', padx=5)
        
        # Main content
        content_frame = ttk.Frame(self.current_frame, style='Card.TFrame')
        content_frame.pack(fill='both', expand=True)
        
        # Left panel - Input
        left_frame = ttk.Frame(content_frame, style='Card.TFrame')
        left_frame.pack(side='left', fill='y', padx=(0, 5))
        
        # Title for left panel
        title_frame = ttk.Frame(left_frame, style='Card.TFrame')
        title_frame.pack(fill='x', padx=5, pady=(5, 0))
        ttk.Label(title_frame, text="📝 PROCESS DEFINITION", style='Title.TLabel').pack(fill='x', padx=10, pady=5)
        
        # Input container
        input_container = ttk.Frame(left_frame, style='Card.TFrame', relief='solid', borderwidth=1)
        input_container.pack(fill='both', expand=True, padx=5, pady=(0, 5))
        
        # Input fields
        input_frame = ttk.Frame(input_container, style='Card.TFrame')
        input_frame.pack(fill='x', padx=10, pady=10)
        
        ttk.Label(input_frame, text="Arrival Time*", font=('Arial', 10, 'bold'),
                 style='Normal.TLabel').grid(row=0, column=0, sticky='w', pady=5)
        self.at_entry = ttk.Entry(input_frame, style='Custom.TEntry', width=15)
        self.at_entry.grid(row=0, column=1, pady=5, padx=5)
        
        ttk.Label(input_frame, text="Burst Time*", font=('Arial', 10, 'bold'),
                 style='Normal.TLabel').grid(row=1, column=0, sticky='w', pady=5)
        self.bt_entry = ttk.Entry(input_frame, style='Custom.TEntry', width=15)
        self.bt_entry.grid(row=1, column=1, pady=5, padx=5)
        
        self.priority_entry = None
        self.quantum_entry = None
        self.quantum_update_btn = None
        
        # Priority section for PRIORITY algorithm
        if "PRIORITY" in algorithm_name:
            ttk.Label(input_frame, text="Priority*", font=('Arial', 10, 'bold'),
                     style='Normal.TLabel').grid(row=2, column=0, sticky='w', pady=5)
            self.priority_entry = ttk.Entry(input_frame, style='Custom.TEntry', width=15)
            self.priority_entry.grid(row=2, column=1, pady=5, padx=5)
            
            # Quick Priority Editor button
            priority_editor_btn = ttk.Button(input_frame, text="⚡ Quick Priority Editor", 
                                           style='Orange.TButton',
                                           command=self.show_priority_editor)
            priority_editor_btn.grid(row=3, column=0, columnspan=2, pady=5)
        
        # Round Robin section
        if "ROUND ROBIN" in algorithm_name:
            # Quantum section with update button
            quantum_frame = ttk.Frame(input_frame, style='Card.TFrame')
            quantum_frame.grid(row=2, column=0, columnspan=2, sticky='ew', pady=10)
            
            ttk.Label(quantum_frame, text="Round Robin Quantum", font=('Arial', 10, 'bold'),
                     style='Normal.TLabel').pack(anchor='w')
            
            quantum_input_frame = ttk.Frame(quantum_frame, style='Card.TFrame')
            quantum_input_frame.pack(fill='x', pady=5)
            
            self.quantum_entry = ttk.Entry(quantum_input_frame, style='Custom.TEntry', width=10)
            self.quantum_entry.pack(side='left', padx=(0, 5))
            self.quantum_entry.insert(0, str(AppState.get_rr_quantum()))
            
            self.quantum_update_btn = ttk.Button(quantum_input_frame, text="Update Quantum", 
                                               style='Accent.TButton',
                                               command=self.update_quantum)
            self.quantum_update_btn.pack(side='left')
            
            ttk.Label(quantum_frame, text=f"Current Quantum: {AppState.get_rr_quantum()}", 
                     style='Secondary.TLabel', font=('Arial', 9)).pack(anchor='w')
        
        button_frame = ttk.Frame(input_frame, style='Card.TFrame')
        button_frame.grid(row=6, column=0, columnspan=2, pady=10)
        
        ttk.Button(button_frame, text="➕ Add Process", style='Accent.TButton',
                  command=self.add_process).pack(side='left', padx=5)
        ttk.Button(button_frame, text="🔄 Clear", style='Border.TButton',
                  command=self.clear_input).pack(side='left', padx=5)
        
        ttk.Label(input_frame, text="* Required fields", font=('Arial', 8),
                 foreground=COLORS['accent_orange'], background=COLORS['card_bg']).grid(row=7, column=0, columnspan=2, pady=5)
        
        # Process table
        table_title_frame = ttk.Frame(left_frame, style='Card.TFrame')
        table_title_frame.pack(fill='x', padx=5, pady=(5, 0))
        ttk.Label(table_title_frame, text="📊 PROCESS MANAGEMENT", style='Title.TLabel').pack(fill='x', padx=10, pady=5)
        
        table_container = ttk.Frame(left_frame, style='Card.TFrame', relief='solid', borderwidth=1)
        table_container.pack(fill='both', expand=True, padx=5, pady=(0, 5))
        
        table_inner_frame = ttk.Frame(table_container, style='Card.TFrame')
        table_inner_frame.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Define columns based on algorithm
        if "PRIORITY" in algorithm_name:
            columns = ('PID', 'Arrival', 'Burst', 'Priority')
        else:
            columns = ('PID', 'Arrival', 'Burst')
            
        self.process_table = ttk.Treeview(table_inner_frame, columns=columns, show='headings', height=8)
        
        for col in columns:
            self.process_table.heading(col, text=col)
            self.process_table.column(col, width=80 if col != 'PID' else 60)
        
        self.process_table.pack(fill='both', expand=True)
        self.process_table.bind('<<TreeviewSelect>>', self.on_table_select)
        
        table_buttons = ttk.Frame(table_inner_frame, style='Card.TFrame')
        table_buttons.pack(fill='x', pady=5)
        
        ttk.Button(table_buttons, text="🗑️ Delete Selected", style='Red.TButton',
                  command=self.delete_selected).pack(side='left', padx=5)
        ttk.Button(table_buttons, text="💣 Clear All", style='Orange.TButton',
                  command=self.clear_all).pack(side='left', padx=5)
        
        # Right panel - Results
        right_frame = ttk.Frame(content_frame, style='Card.TFrame')
        right_frame.pack(side='left', fill='both', expand=True, padx=5)
        
        # Results title
        results_title_frame = ttk.Frame(right_frame, style='Card.TFrame')
        results_title_frame.pack(fill='x', padx=5, pady=(5, 0))
        ttk.Label(results_title_frame, text="📈 RESULTS", style='Title.TLabel').pack(fill='x', padx=10, pady=5)
        
        results_container = ttk.Frame(right_frame, style='Card.TFrame', relief='solid', borderwidth=1)
        results_container.pack(fill='both', expand=True, padx=5, pady=(0, 5))
        
        results_inner_frame = ttk.Frame(results_container, style='Card.TFrame')
        results_inner_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        run_button = ttk.Button(results_inner_frame, text=f"🚀 RUN {algorithm_name.upper()}", 
                               style='Success.TButton',
                               command=lambda: self.run_algorithm(algorithm_name))
        run_button.pack(pady=10)
        
        # Add Gantt Chart button
        self.gantt_button = ttk.Button(results_inner_frame, text="📊 VIEW GANTT CHART", 
                                      style='Purple.TButton',
                                      command=self.show_gantt_chart)
        self.gantt_button.pack(pady=5)
        self.gantt_button.config(state='disabled')  # Disabled until simulation is run
        
        # Metrics title
        metrics_title_frame = ttk.Frame(results_inner_frame, style='Card.TFrame')
        metrics_title_frame.pack(fill='x', pady=(10, 5))
        ttk.Label(metrics_title_frame, text="PERFORMANCE METRICS", style='Title.TLabel').pack(anchor='w')
        
        metrics_frame = ttk.Frame(results_inner_frame, style='Card.TFrame')
        metrics_frame.pack(fill='x', pady=5)
        
        self.wait_label = ttk.Label(metrics_frame, text="Avg Waiting Time: N/A",
                                   style='Normal.TLabel')
        self.wait_label.pack(anchor='w', pady=2)
        
        self.turnaround_label = ttk.Label(metrics_frame, text="Avg Turnaround Time: N/A",
                                         style='Normal.TLabel')
        self.turnaround_label.pack(anchor='w', pady=2)
        
        self.throughput_label = ttk.Label(metrics_frame, text="Throughput: N/A",
                                         style='Normal.TLabel')
        self.throughput_label.pack(anchor='w', pady=2)
        
        self.efficiency_label = ttk.Label(metrics_frame, text="CPU Efficiency: N/A",
                                         style='Normal.TLabel')
        self.efficiency_label.pack(anchor='w', pady=2)
        
        # Process details title
        details_title_frame = ttk.Frame(results_inner_frame, style='Card.TFrame')
        details_title_frame.pack(fill='x', pady=(10, 5))
        ttk.Label(details_title_frame, text="🔍 PROCESS DETAILS", style='Title.TLabel').pack(anchor='w')
        
        details_frame = ttk.Frame(results_inner_frame, style='Card.TFrame')
        details_frame.pack(fill='both', expand=True, pady=5)
        
        self.details_text = scrolledtext.ScrolledText(details_frame, 
                                                    height=8, bg=COLORS['card_bg'], 
                                                    fg=COLORS['text_primary'],
                                                    insertbackground=COLORS['text_primary'])
        self.details_text.pack(fill='both', expand=True, padx=5, pady=5)
        self.details_text.insert('1.0', 'Select a process or run simulation for details')
        self.details_text.config(state='disabled')
        
        # Enhanced Footer
        footer_frame = ttk.Frame(self.current_frame, style='Card.TFrame')
        footer_frame.pack(side='bottom', fill='x', pady=5)
        
        ttk.Label(footer_frame, text="⌨️ Shortcuts: F11=Fullscreen | Ctrl+T=Theme | Esc=Exit Fullscreen", 
                 font=('Arial', 8), foreground=COLORS['text_secondary'],
                 background=COLORS['background']).pack()
        
        ttk.Label(footer_frame, text="🎓 Educational Platform by Aman Ali Butt and Zain Zoy",
                 font=('Arial', 9, 'italic'), foreground=COLORS['text_secondary'],
                 background=COLORS['background']).pack()
        
        self.update_process_table()
    
    def show_priority_editor(self):
        """Show a quick priority editor window for bulk priority assignment"""
        if not AppState.processes:
            messagebox.showwarning("Warning", "No processes to edit! Please add some processes first.")
            return
        
        # Create priority editor window
        priority_window = tk.Toplevel(self.root)
        priority_window.title("⚡ Quick Priority Editor")
        priority_window.geometry("600x500")
        priority_window.configure(bg=COLORS['background'])
        priority_window.transient(self.root)
        priority_window.grab_set()
        
        # Add fullscreen capability
        priority_window.bind('<F11>', lambda e: self.toggle_window_fullscreen(priority_window))
        priority_window.bind('<Escape>', lambda e: priority_window.attributes('-fullscreen', False))
        
        # Enhanced Header with fullscreen option
        header_frame = ttk.Frame(priority_window, style='Card.TFrame')
        header_frame.pack(fill='x', padx=20, pady=10)
        
        # Title and fullscreen button
        title_frame = ttk.Frame(header_frame, style='Card.TFrame')
        title_frame.pack(fill='x')
        
        ttk.Label(title_frame, text="⚡ Quick Priority Editor", 
                 font=('Arial', 16, 'bold'), style='Header.TLabel').pack(side='left')
        
        # Fullscreen button
        fullscreen_btn = ttk.Button(title_frame, text="🔳 Fullscreen (F11)", 
                                   style='Accent.TButton',
                                   command=lambda: self.toggle_window_fullscreen(priority_window))
        fullscreen_btn.pack(side='right')
        
        ttk.Label(header_frame, text="🎯 Set priorities for all processes quickly and efficiently", 
                 font=('Arial', 10), style='Subheader.TLabel').pack(pady=(5,0))
        
        # Main content
        main_frame = ttk.Frame(priority_window, style='Card.TFrame')
        main_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Quick options
        options_frame = ttk.Frame(main_frame, style='Card.TFrame')
        options_frame.pack(fill='x', pady=10)
        
        ttk.Label(options_frame, text="🚀 Quick Apply (Immediate):", font=('Arial', 12, 'bold'),
                 style='Title.TLabel').pack(anchor='w')
        
        ttk.Label(options_frame, text="These buttons apply changes immediately and close the window", 
                 font=('Arial', 9), style='Secondary.TLabel').pack(anchor='w', pady=(0, 5))
        
        quick_buttons_frame = ttk.Frame(options_frame, style='Card.TFrame')
        quick_buttons_frame.pack(fill='x', pady=5)
        
        ttk.Button(quick_buttons_frame, text="✅ Set All to 1", style='Accent.TButton',
                  command=lambda: self.quick_apply_priorities(1, "all", priority_window)).pack(side='left', padx=5)
        ttk.Button(quick_buttons_frame, text="✅ Sequential (1,2,3...)", style='Success.TButton',
                  command=lambda: self.quick_apply_priorities(None, "sequential", priority_window)).pack(side='left', padx=5)
        ttk.Button(quick_buttons_frame, text="✅ Random (1-10)", style='Orange.TButton',
                  command=lambda: self.quick_apply_priorities(None, "random", priority_window)).pack(side='left', padx=5)
        
        # Separator
        separator = ttk.Frame(options_frame, height=2, style='Card.TFrame')
        separator.pack(fill='x', pady=10)
        
        # Manual editing options
        ttk.Label(options_frame, text="🔧 Manual Editing:", font=('Arial', 12, 'bold'),
                 style='Title.TLabel').pack(anchor='w')
        
        ttk.Label(options_frame, text="These buttons fill the fields below for manual review before applying", 
                 font=('Arial', 9), style='Secondary.TLabel').pack(anchor='w', pady=(0, 5))
        
        manual_buttons_frame = ttk.Frame(options_frame, style='Card.TFrame')
        manual_buttons_frame.pack(fill='x', pady=5)
        
        ttk.Button(manual_buttons_frame, text="📝 Fill All with 1", style='Border.TButton',
                  command=lambda: self.set_all_priorities(1, priority_entries)).pack(side='left', padx=5)
        ttk.Button(manual_buttons_frame, text="📝 Fill Sequential", style='Border.TButton',
                  command=lambda: self.set_sequential_priorities(priority_entries)).pack(side='left', padx=5)
        ttk.Button(manual_buttons_frame, text="📝 Fill Random", style='Border.TButton',
                  command=lambda: self.set_random_priorities(priority_entries)).pack(side='left', padx=5)
        
        # Individual process editors
        ttk.Label(main_frame, text="Individual Process Priorities:", font=('Arial', 12, 'bold'),
                 style='Title.TLabel').pack(anchor='w', pady=(20, 5))
        
        # Scrollable frame for process entries
        canvas = tk.Canvas(main_frame, bg=COLORS['card_bg'], height=200)
        scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas, style='Card.TFrame')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Create priority entries for each process
        priority_entries = {}
        for i, process in enumerate(AppState.processes):
            process_frame = ttk.Frame(scrollable_frame, style='Card.TFrame')
            process_frame.pack(fill='x', padx=5, pady=2)
            
            ttk.Label(process_frame, text=f"P{process.pid} (AT:{process.arrival_time}, BT:{process.burst_time}):",
                     font=('Arial', 10), style='Normal.TLabel').pack(side='left')
            
            priority_entry = ttk.Entry(process_frame, style='Custom.TEntry', width=8)
            priority_entry.pack(side='right', padx=5)
            priority_entry.insert(0, str(process.priority))
            priority_entries[process.pid] = priority_entry
        
        # Buttons
        button_frame = ttk.Frame(priority_window, style='Card.TFrame')
        button_frame.pack(fill='x', padx=20, pady=10)
        
        ttk.Button(button_frame, text="✅ Apply Changes", style='Success.TButton',
                  command=lambda: self.apply_priority_changes(priority_entries, priority_window)).pack(side='left', padx=5)
        ttk.Button(button_frame, text="❌ Cancel", style='Red.TButton',
                  command=priority_window.destroy).pack(side='right', padx=5)
    
    def quick_apply_priorities(self, priority_value, mode, window):
        """Quickly apply priority changes and close window"""
        try:
            changes_made = 0
            
            if mode == "all":
                # Set all processes to the same priority
                for process in AppState.processes:
                    if process.priority != priority_value:
                        process.priority = priority_value
                        changes_made += 1
                        
            elif mode == "sequential":
                # Set priorities sequentially (1, 2, 3, ...)
                for i, process in enumerate(AppState.processes, 1):
                    if process.priority != i:
                        process.priority = i
                        changes_made += 1
                        
            elif mode == "random":
                # Set random priorities between 1 and 10
                import random
                for process in AppState.processes:
                    new_priority = random.randint(1, 10)
                    if process.priority != new_priority:
                        process.priority = new_priority
                        changes_made += 1
            
            window.destroy()
            self.update_process_table()
            self.clear_results()
            
            mode_names = {
                "all": f"all processes to priority {priority_value}",
                "sequential": "processes with sequential priorities (1,2,3...)",
                "random": "processes with random priorities (1-10)"
            }
            
            messagebox.showinfo("Success", f"✅ Applied {mode_names[mode]}!\nUpdated {changes_made} processes.")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to apply priorities: {str(e)}")
    
    def set_all_priorities(self, priority, priority_entries):
        """Set all processes to the same priority (for manual editing)"""
        for entry in priority_entries.values():
            entry.delete(0, tk.END)
            entry.insert(0, str(priority))
    
    def set_sequential_priorities(self, priority_entries):
        """Set priorities sequentially (1, 2, 3, ...) (for manual editing)"""
        for i, (pid, entry) in enumerate(priority_entries.items(), 1):
            entry.delete(0, tk.END)
            entry.insert(0, str(i))
    
    def set_random_priorities(self, priority_entries):
        """Set random priorities between 1 and 10 (for manual editing)"""
        import random
        for entry in priority_entries.values():
            entry.delete(0, tk.END)
            entry.insert(0, str(random.randint(1, 10)))
    
    def apply_priority_changes(self, priority_entries, window):
        """Apply the priority changes to all processes"""
        try:
            changes_made = 0
            for pid, entry in priority_entries.items():
                new_priority = int(entry.get())
                if new_priority < 0:
                    raise ValueError(f"Priority for P{pid} must be >= 0")
                
                # Find and update the process
                for process in AppState.processes:
                    if process.pid == pid:
                        if process.priority != new_priority:
                            process.priority = new_priority
                            changes_made += 1
                        break
            
            window.destroy()
            self.update_process_table()
            self.clear_results()
            
            if changes_made > 0:
                messagebox.showinfo("Success", f"Updated priorities for {changes_made} processes!")
            else:
                messagebox.showinfo("Info", "No changes were made.")
                
        except ValueError as e:
            messagebox.showerror("Error", f"Invalid priority value! {str(e)}")
    
    def update_quantum(self):
        """Update the global quantum value for Round Robin"""
        try:
            quantum = int(self.quantum_entry.get())
            if quantum <= 0:
                raise ValueError("Quantum must be positive")
            
            AppState.set_rr_quantum(quantum)
            messagebox.showinfo("Success", f"Quantum updated to {quantum}")
            
            # Update the current quantum display
            for widget in self.quantum_entry.master.winfo_children():
                if isinstance(widget, ttk.Label) and "Current Quantum" in widget.cget('text'):
                    widget.config(text=f"Current Quantum: {quantum}")
                    break
                    
        except ValueError as e:
            messagebox.showerror("Error", f"Invalid quantum value! {str(e)}")
    
    def add_process(self):
        try:
            at = self.at_entry.get()
            bt = self.bt_entry.get()
            
            if not at or not bt:
                messagebox.showerror("Error", "Please fill in all required fields!")
                return
            
            at = int(at)
            bt = int(bt)
            priority = int(self.priority_entry.get()) if self.priority_entry and self.priority_entry.get() else 0
            
            if at < 0 or bt <= 0:
                raise ValueError("Arrival time must be ≥ 0 and burst time must be > 0")
            
            if self.editing_pid is None:
                AppState.add_process(at, bt, priority)
                messagebox.showinfo("Success", f"Process P{AppState.next_pid - 1} added successfully!")
            else:
                AppState.edit_process(self.editing_pid, at, bt, priority)
                messagebox.showinfo("Success", f"Process P{self.editing_pid} updated successfully!")
                self.editing_pid = None
            
            self.clear_input()
            self.update_process_table()
            self.clear_results()
            
        except ValueError as e:
            messagebox.showerror("Error", f"Invalid input! {str(e)}")
    
    def clear_input(self):
        self.at_entry.delete(0, tk.END)
        self.bt_entry.delete(0, tk.END)
        if self.priority_entry:
            self.priority_entry.delete(0, tk.END)
        self.editing_pid = None
    
    def on_table_select(self, event):
        selection = self.process_table.selection()
        if selection:
            item = selection[0]
            values = self.process_table.item(item, 'values')
            pid = int(values[0])
            
            process = next((p for p in AppState.processes if p.pid == pid), None)
            if process:
                self.editing_pid = pid
                self.at_entry.delete(0, tk.END)
                self.at_entry.insert(0, str(process.arrival_time))
                self.bt_entry.delete(0, tk.END)
                self.bt_entry.insert(0, str(process.burst_time))
                
                if self.priority_entry:
                    self.priority_entry.delete(0, tk.END)
                    self.priority_entry.insert(0, str(process.priority))
    
    def delete_selected(self):
        selection = self.process_table.selection()
        if selection:
            item = selection[0]
            pid = int(self.process_table.item(item, 'values')[0])
            
            if messagebox.askyesno("Confirm", f"Delete Process P{pid}?"):
                AppState.delete_process(pid)
                self.update_process_table()
                self.clear_results()
                messagebox.showinfo("Success", f"Process P{pid} deleted!")
    
    def clear_all(self):
        if messagebox.askyesno("Confirm", "Delete ALL processes?"):
            AppState.clear_all()
            self.update_process_table()
            self.clear_results()
            self.clear_input()
            messagebox.showinfo("Success", "All processes cleared!")
    
    def run_algorithm(self, algorithm_name):
        if not AppState.processes:
            messagebox.showerror("Error", "Please add at least one process!")
            return
        
        processes = AppState.get_process_list()
        
        if "FCFS" in algorithm_name:
            results = SchedulerLogic.run_fcfs(processes)
        elif "SJF" in algorithm_name:
            results = SchedulerLogic.run_sjf(processes)
        elif "SRTF" in algorithm_name:
            results = SchedulerLogic.run_srtf(processes)
        elif "PRIORITY" in algorithm_name:
            results = SchedulerLogic.run_priority(processes)
        elif "ROUND ROBIN" in algorithm_name:
            results = SchedulerLogic.run_rr(processes)
        else:
            results = SchedulerLogic.run_fcfs(processes)
        
        processed_list, avg_wait, avg_turnaround, timeline = results
        
        # Store timeline data for Gantt chart
        self.current_timeline = timeline
        self.current_algorithm = algorithm_name
        
        # Enable Gantt chart button
        self.gantt_button.config(state='normal')
        
        # Update metrics
        self.wait_label.config(text=f"Avg Waiting Time: {avg_wait:.2f} units")
        self.turnaround_label.config(text=f"Avg Turnaround Time: {avg_turnaround:.2f} units")
        
        # Calculate additional metrics
        total_time = max(p.completion_time for p in processed_list) if processed_list else 0
        throughput = len(processed_list) / total_time if total_time > 0 else 0
        busy_time = sum(p.burst_time for p in processed_list)
        efficiency = (busy_time / total_time * 100) if total_time > 0 else 0
        
        self.throughput_label.config(text=f"Throughput: {throughput:.3f} processes/unit")
        self.efficiency_label.config(text=f"CPU Efficiency: {efficiency:.1f}%")
        
        # Update process details
        details_text = f"📊 Algorithm: {algorithm_name}\n"
        details_text += f"📈 Total Processes: {len(processed_list)}\n"
        details_text += f"⏱️ Total Time: {total_time} units\n\n"
        details_text += "🔍 Process Details:\n"
        for p in processed_list:
            details_text += f"P{p.pid}: AT={p.arrival_time}, BT={p.burst_time}"
            if "PRIORITY" in algorithm_name:
                details_text += f", Priority={p.priority}"
            details_text += f", CT={p.completion_time}, WT={p.waiting_time:.1f}, TAT={p.turnaround_time:.1f}\n"
        
        self.details_text.config(state='normal')
        self.details_text.delete('1.0', tk.END)
        self.details_text.insert('1.0', details_text)
        self.details_text.config(state='disabled')
    
    def show_gantt_chart(self):
        if not self.current_timeline:
            messagebox.showwarning("Warning", "Please run a simulation first!")
            return
        
        GanttChartWindow(self.root, self.current_timeline, self.current_algorithm)
    
    def update_process_table(self):
        for item in self.process_table.get_children():
            self.process_table.delete(item)
        
        for process in AppState.processes:
            if len(self.process_table['columns']) == 4:  # Priority scheduling
                self.process_table.insert('', 'end', values=(
                    process.pid, process.arrival_time, process.burst_time, process.priority
                ))
            else:  # Other algorithms
                self.process_table.insert('', 'end', values=(
                    process.pid, process.arrival_time, process.burst_time
                ))
    
    def clear_results(self):
        self.wait_label.config(text="Avg Waiting Time: N/A")
        self.turnaround_label.config(text="Avg Turnaround Time: N/A")
        self.throughput_label.config(text="Throughput: N/A")
        self.efficiency_label.config(text="CPU Efficiency: N/A")
        
        self.details_text.config(state='normal')
        self.details_text.delete('1.0', tk.END)
        self.details_text.insert('1.0', 'Select a process or run simulation for details')
        self.details_text.config(state='disabled')
        
        self.current_timeline = []
        self.gantt_button.config(state='disabled')