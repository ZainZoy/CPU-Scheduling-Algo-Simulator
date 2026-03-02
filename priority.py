# CPU Scheduling Simulator - Priority Algorithm
# Authors: Zain Zoy (271057018), Aman Ali (271060136)
# Session: Fall 2025, Section: C

def run_priority(processes):
    if not processes:
        return [], 0, 0, []
        
    ready_queue = sorted(processes, key=lambda p: p.arrival_time)
    executed_processes = []
    timeline = []
    current_time = 0

    while ready_queue:
        arrived = [p for p in ready_queue if p.arrival_time <= current_time]

        if not arrived:
            next_arrival = min(p.arrival_time for p in ready_queue)
            timeline.append((None, current_time, next_arrival))
            current_time = next_arrival
            continue
        
        selected_process = min(arrived, key=lambda p: (p.priority, p.arrival_time))
        ready_queue.remove(selected_process)
        
        selected_process.start_time = current_time
        selected_process.completion_time = current_time + selected_process.burst_time
        timeline.append((selected_process, current_time, selected_process.completion_time))
        current_time = selected_process.completion_time
        executed_processes.append(selected_process)

    return _calculate_metrics(executed_processes) + (timeline,)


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