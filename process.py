# CPU Scheduling Simulator - Process Management
# Authors: Zain Zoy (271057018), Aman Ali (271060136)
# Session: Fall 2025, Section: C

import copy
from config import COLORS

class Process:
    def __init__(self, pid, arrival_time, burst_time, priority=0):
        self.pid = pid
        self.arrival_time = arrival_time
        self.burst_time = burst_time
        self.priority = priority
        
        # Runtime properties
        self.remaining_time = burst_time
        self.start_time = -1
        self.completion_time = 0
        self.waiting_time = 0
        self.turnaround_time = 0

    def get_color(self):
        """Returns a color for visualization based on PID"""
        colors = [COLORS['accent_blue'], COLORS['accent_green'], COLORS['accent_orange'], 
                 COLORS['accent_purple'], COLORS['accent_yellow'], COLORS['accent_red'],
                 '#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
        return colors[(self.pid - 1) % len(colors)]


class GlobalState:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(GlobalState, cls).__new__(cls)
            cls._instance.processes = []
            cls._instance.next_pid = 1
            cls._instance.rr_quantum = 2  # Global quantum for RR
        return cls._instance

    def add_process(self, at, bt, priority=0):
        p = Process(self._instance.next_pid, at, bt, priority)
        self._instance.processes.append(p)
        self._instance.next_pid += 1
        self.processes.sort(key=lambda x: x.arrival_time)
        return p

    def delete_process(self, pid):
        self.processes = [p for p in self.processes if p.pid != pid]

    def get_process_list(self):
        return [copy.deepcopy(p) for p in self.processes]
    
    def clear_all(self):
        self.processes = []
        self._instance.next_pid = 1

    def edit_process(self, pid, at, bt, priority):
        for p in self.processes:
            if p.pid == pid:
                p.arrival_time = at
                p.burst_time = bt
                p.priority = priority
                self.processes.sort(key=lambda x: x.arrival_time)
                return True
        return False

    def set_rr_quantum(self, quantum):
        """Set the global quantum for Round Robin algorithm"""
        self._instance.rr_quantum = quantum

    def get_rr_quantum(self):
        """Get the global quantum for Round Robin algorithm"""
        return self._instance.rr_quantum


# Global instance
AppState = GlobalState()