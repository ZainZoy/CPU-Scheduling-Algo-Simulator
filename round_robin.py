# CPU Scheduling Simulator - Round Robin Algorithm
# Authors: Zain Zoy (271057018), Aman Ali (271060136)
# Session: Fall 2025, Section: C

from process import AppState

def run_rr(processes):
    if not processes:
        return [], 0, 0, []
    
    # Use global quantum
    quantum = AppState.get_rr_quantum()
    
    all_processes = sorted(processes, key=lambda p: p.arrival_time)
    ready_queue = []
    executed_processes = []
    timeline = []
    current_time = 0
    process_index = 0
    
    while len(executed_processes) < len(all_processes):
        while process_index < len(all_processes) and all_processes[process_index].arrival_time <= current_time:
            ready_queue.append(all_processes[process_index])
            process_index += 1
        
        if not ready_queue:
            if process_index < len(all_processes):
                next_arrival = all_processes[process_index].arrival_time
                timeline.append((None, current_time, next_arrival))
                current_time = next_arrival
                continue
            else:
                break
        
        current_process = ready_queue.pop(0)
        
        if current_process.start_time == -1:
            current_process.start_time = current_time
        
        run_time = min(current_process.remaining_time, quantum)
        end_time = current_time + run_time
        timeline.append((current_process, current_time, end_time))
        current_process.remaining_time -= run_time
        current_time = end_time
        
        while process_index < len(all_processes) and all_processes[process_index].arrival_time <= current_time:
            ready_queue.append(all_processes[process_index])
            process_index += 1
        
        if current_process.remaining_time <= 0:
            current_process.completion_time = current_time
            executed_processes.append(current_process)
        else:
            ready_queue.append(current_process)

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