# CPU Scheduling Simulator - Gantt Chart Visualization
# Authors: Zain Zoy (271057018), Aman Ali (271060136)
# Session: Fall 2025, Section: C

import tkinter as tk
from tkinter import ttk
from config import COLORS, get_process_color

class GanttChartWindow:
    def __init__(self, parent, timeline_data, algorithm_name):
        self.window = tk.Toplevel(parent)
        self.window.title(f"📊 Gantt Chart - {algorithm_name}")
        self.window.configure(bg=COLORS['background'])
        self.window.geometry("1200x700")
        
        self.window.bind('<F11>', self.toggle_fullscreen)
        self.window.bind('<Escape>', lambda e: self.window.attributes('-fullscreen', False))
        
        header_frame = ttk.Frame(self.window, style='Card.TFrame')
        header_frame.pack(fill='x', padx=20, pady=10)
        
        ttk.Label(header_frame, text=f"📊 Gantt Chart - {algorithm_name}", 
                 font=('Arial', 18, 'bold'), style='Header.TLabel').pack(side='left')
        
        ttk.Button(header_frame, text="🔳 Fullscreen (F11)", style='Accent.TButton',
                  command=self.toggle_fullscreen).pack(side='right')
        
        main_frame = ttk.Frame(self.window)
        main_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        canvas_frame = ttk.Frame(main_frame)
        canvas_frame.pack(fill='both', expand=True)
        
        v_scrollbar = ttk.Scrollbar(canvas_frame, orient='vertical')
        h_scrollbar = ttk.Scrollbar(canvas_frame, orient='horizontal')
        
        self.canvas = tk.Canvas(canvas_frame, bg=COLORS['card_bg'], 
                               highlightbackground=COLORS['border'],
                               yscrollcommand=v_scrollbar.set,
                               xscrollcommand=h_scrollbar.set,
                               scrollregion=(0, 0, 2000, 2000))  # Large scrollable area
        
        v_scrollbar.config(command=self.canvas.yview)
        h_scrollbar.config(command=self.canvas.xview)
        
        # Pack scrollbars and canvas
        v_scrollbar.pack(side='right', fill='y')
        h_scrollbar.pack(side='bottom', fill='x')
        self.canvas.pack(side='left', fill='both', expand=True)
        
        # Draw the chart
        self.draw_gantt_chart(timeline_data, algorithm_name)
        
        # Update scroll region after drawing
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        
        # Close button with shortcut info
        footer_frame = ttk.Frame(self.window)
        footer_frame.pack(pady=10)
        
        ttk.Label(footer_frame, text="💡 Press F11 for fullscreen, Esc to exit fullscreen", 
                 font=('Arial', 9), foreground=COLORS['text_secondary'],
                 background=COLORS['background']).pack()
        
        close_btn = ttk.Button(footer_frame, text="❌ Close", style='Red.TButton',
                             command=self.window.destroy)
        close_btn.pack(pady=5)
    
    def toggle_fullscreen(self, event=None):
        """Toggle fullscreen mode for Gantt chart"""
        current_state = self.window.attributes('-fullscreen')
        self.window.attributes('-fullscreen', not current_state)
        return "break"
    
    def draw_gantt_chart(self, timeline_data, algorithm_name):
        if not timeline_data:
            self.canvas.create_text(600, 300, text="No timeline data available", 
                                  fill=COLORS['text_secondary'], font=('Arial', 14))
            return
        
        # Calculate dimensions
        total_time = max(end for _, _, end in timeline_data)
        processes = sorted(list(set(p.pid for p, _, _ in timeline_data if p is not None)))
        
        # Calculate required canvas size
        canvas_width = max(1200, total_time * 80 + 200)  # Dynamic width based on timeline
        canvas_height = max(600, len(processes) * 80 + 200)  # Dynamic height based on process count
        
        # Set canvas size
        self.canvas.config(width=min(1200, canvas_width), height=min(600, canvas_height))
        
        margin = 80
        row_height = 40
        time_scale = (canvas_width - 2 * margin) / max(total_time, 1)
        
        # Draw title
        self.canvas.create_text(canvas_width // 2, 30, 
                              text=f"CPU Scheduling Gantt Chart - {algorithm_name}",
                              fill=COLORS['text_primary'], font=('Arial', 16, 'bold'))
        
        # Draw timeline axis
        self.canvas.create_line(margin, margin, canvas_width - margin, margin, 
                              fill=COLORS['text_primary'], width=2)
        
        # Draw time markers
        for time in range(0, total_time + 1):
            x = margin + time * time_scale
            self.canvas.create_line(x, margin - 5, x, margin + 5, 
                                  fill=COLORS['text_primary'], width=1)
            if time % max(1, total_time // 20) == 0 or time == total_time:  # Show fewer labels for large timelines
                self.canvas.create_text(x, margin - 20, text=str(time), 
                                      fill=COLORS['text_primary'], font=('Arial', 10))
        
        # Draw process rows
        for i, pid in enumerate(processes):
            y = margin + 40 + i * (row_height + 10)
            
            # Process label
            self.canvas.create_text(margin - 40, y + row_height // 2, 
                                  text=f"P{pid}", fill=COLORS['text_primary'], 
                                  font=('Arial', 12, 'bold'))
            
            # Draw process timeline
            self.canvas.create_line(margin, y + row_height // 2, 
                                  canvas_width - margin, y + row_height // 2,
                                  fill=COLORS['border'], width=1)
            
            # Draw process segments
            segments = [(start, end) for p, start, end in timeline_data if p and p.pid == pid]
            for start, end in segments:
                x1 = margin + start * time_scale
                x2 = margin + end * time_scale
                color = get_process_color(pid)
                
                # Draw the process block
                self.canvas.create_rectangle(x1, y, x2, y + row_height,
                                           fill=color, outline=COLORS['border'], width=2)
                
                # Draw process label inside block
                duration = end - start
                if (x2 - x1) > 30:  # Only show text if there's enough space
                    self.canvas.create_text((x1 + x2) // 2, y + row_height // 2,
                                          text=f"P{pid} ({duration})",
                                          fill='white', font=('Arial', 10, 'bold'))
                
                # Draw start and end times
                if time_scale > 20:  # Only show times if scale is large enough
                    self.canvas.create_text(x1, y - 15, text=str(start),
                                          fill=COLORS['text_secondary'], font=('Arial', 8))
                    self.canvas.create_text(x2, y - 15, text=str(end),
                                          fill=COLORS['text_secondary'], font=('Arial', 8))
        
        # Draw idle time
        idle_segments = [(start, end) for _, start, end in timeline_data if _ is None]
        if idle_segments:
            y = margin + 40 + len(processes) * (row_height + 10)
            
            # Idle label
            self.canvas.create_text(margin - 40, y + row_height // 2,
                                  text="IDLE", fill=COLORS['text_primary'],
                                  font=('Arial', 12, 'bold'))
            
            # Draw idle timeline
            self.canvas.create_line(margin, y + row_height // 2,
                                  canvas_width - margin, y + row_height // 2,
                                  fill=COLORS['border'], width=1)
            
            for start, end in idle_segments:
                x1 = margin + start * time_scale
                x2 = margin + end * time_scale
                
                # Draw idle block
                self.canvas.create_rectangle(x1, y, x2, y + row_height,
                                           fill='#666666', outline=COLORS['border'], width=2)
                
                # Draw idle label
                duration = end - start
                if (x2 - x1) > 30:
                    self.canvas.create_text((x1 + x2) // 2, y + row_height // 2,
                                          text=f"IDLE ({duration})",
                                          fill='white', font=('Arial', 10))
                
                # Draw start and end times
                if time_scale > 20:
                    self.canvas.create_text(x1, y - 15, text=str(start),
                                          fill=COLORS['text_secondary'], font=('Arial', 8))
                    self.canvas.create_text(x2, y - 15, text=str(end),
                                          fill=COLORS['text_secondary'], font=('Arial', 8))
        
        # Draw legend
        legend_y = margin + 50 + (len(processes) + (1 if idle_segments else 0)) * (row_height + 10) + 20
        self.canvas.create_text(canvas_width // 2, legend_y, text="Process Legend",
                              fill=COLORS['text_primary'], font=('Arial', 12, 'bold'))
        
        legend_x = margin
        for i, pid in enumerate(processes):
            if i % 8 == 0 and i > 0:
                legend_x = margin
                legend_y += 30
            
            color = get_process_color(pid)
            self.canvas.create_rectangle(legend_x, legend_y, legend_x + 20, legend_y + 15,
                                       fill=color, outline=COLORS['border'])
            self.canvas.create_text(legend_x + 30, legend_y + 7, text=f"P{pid}",
                                  fill=COLORS['text_primary'], font=('Arial', 10),
                                  anchor='w')
            legend_x += 80
        
        # Update scroll region to encompass all drawn items
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))