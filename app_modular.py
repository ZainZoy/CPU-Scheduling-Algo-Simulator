#!/usr/bin/env python3
"""
CPU Scheduling Simulator - Modular Version
Educational Platform by Aman Ali Butt and Zain Zoy

This is the main entry point for the CPU scheduling simulator.

Modules:
- config.py: Colors and constants
- process.py: Process class and global state management
- fcfs.py: First Come First Serve algorithm
- sjf.py: Shortest Job First algorithm
- srtf.py: Shortest Remaining Time First algorithm
- priority.py: Priority scheduling algorithm
- round_robin.py: Round Robin algorithm
- scheduler_logic.py: Main scheduler logic coordinator
- gantt_chart.py: Gantt chart visualization
- main_app.py: Main application GUI
"""

import tkinter as tk
from main_app import CPUSchedulingApp

if __name__ == "__main__":
    root = tk.Tk()
    app = CPUSchedulingApp(root)
    root.mainloop()