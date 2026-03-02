# CPU Scheduling Simulator - SRTF Algorithm
# Authors: Zain Zoy (271057018), Aman Ali (271060136)
# Session: Fall 2025, Section: C

import heapq

def run_srtf(processes):
    if not processes:
        return [], 0, 0, []
        
    all_processes = sorted(processes, key=lambda p: p.arrival_time)
    executed_processes = []
    timeline = []
    ready_queue = []
    current_time = 0
    process_index = 0
    current_process = None
    
    while process_index < len(all_processes) or ready_queue or current_process:
        while process_index < len(all_processes) and all_processes[process_index].arrival_time <= current_time:
            heapq.heappush(ready_queue, (all_processes[process_index].remaining_time, all_processes[process_index].pid, all_processes[process_index]))
            process_index += 1
        
        if current_process:
            heapq.heappush(ready_queue, (current_process.remaining_time, current_process.pid, current_process))
            current_process = None
        
        if not ready_queue:
            if process_index < len(all_processes):
                next_time = all_processes[process_index].arrival_time
                if current_time < next_time:
                    timeline.append((None, current_time, next_time))
                current_time = next_time
                continue
            else:
                break
        
        _, _, current_process = heapq.heappop(ready_queue)
        
        if current_process.start_time == -1:
            current_process.start_time = current_time
        
        next_event_time = current_time + current_process.remaining_time
        if process_index < len(all_processes):
            next_event_time = min(next_event_time, all_processes[process_index].arrival_time)
        
        run_time = next_event_time - current_time
        current_process.remaining_time -= run_time
        timeline.append((current_process, current_time, next_event_time))
        current_time = next_event_time
        
        if current_process.remaining_time <= 0:
            current_process.completion_time = current_time
            executed_processes.append(current_process)
            current_process = None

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