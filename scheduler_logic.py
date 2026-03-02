# CPU Scheduling Simulator - Main Scheduler Logic
# Authors: Zain Zoy (271057018), Aman Ali (271060136)
# Session: Fall 2025, Section: C

from fcfs import run_fcfs
from sjf import run_sjf
from srtf import run_srtf
from priority import run_priority
from round_robin import run_rr

class SchedulerLogic:
    @staticmethod
    def run_fcfs(processes):
        return run_fcfs(processes)

    @staticmethod
    def run_sjf(processes):
        return run_sjf(processes)

    @staticmethod
    def run_srtf(processes):
        return run_srtf(processes)

    @staticmethod
    def run_priority(processes):
        return run_priority(processes)

    @staticmethod
    def run_rr(processes):
        return run_rr(processes)