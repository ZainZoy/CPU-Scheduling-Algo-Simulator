# CPU Scheduling Simulator - FCFS Algorithm
# Authors: Zain Zoy (271057018), Aman Ali (271060136)
# Session: Fall 2025, Section: C

def run_fcfs(processes):
    if not processes:
        return [], 0, 0, []
        
    proc_queue = sorted(processes, key=lambda x: x.arrival_time)
    current_time = 0
    timeline = []

    for p in proc_queue:
        if current_time < p.arrival_time:
            timeline.append((None, current_time, p.arrival_time))
            current_time = p.arrival_time
        
        p.start_time = current_time
        p.completion_time = p.start_time + p.burst_time
        timeline.append((p, p.start_time, p.completion_time))
        current_time = p.completion_time

    return _calculate_metrics(proc_queue) + (timeline,)


def _calculate_metrics(processed_list):
    total_wait = 0
    total_turnaround = 0
    
    for p in processed_list:
        if p.start_time != -1:
            p.turnaround_time = p.completion_time - p.arrival_time
            p.waiting_time = p.turnaround_time - p.burst_time
            total_wait += p.waiting_time
            total_turnaround += p.turnaround_time

    num_processes = len(processed_list)
    avg_wait = total_wait / num_processes if num_processes else 0
    avg_turnaround = total_turnaround / num_processes if num_processes else 0
    
    return processed_list, avg_wait, avg_turnaround