queue = [0,1,2,3]
clock = 0
time_quantum = 2

processes = [
    {"pid": 1, "burst": 5, "remaining": 5, "arrival": 0, "completion": None},
    {"pid": 2, "burst": 3, "remaining": 3, "arrival": 0, "completion": None},
    {"pid": 3, "burst": 7, "remaining": 7, "arrival": 0, "completion": None},
    {"pid": 4, "burst": 2, "remaining": 2, "arrival": 0, "completion": None}
]


while any (p["remaining"] > 0 for p in processes):
    current_index = queue.pop(0)
    current_process = processes[current_index]

    run_time = min(time_quantum, current_process["remaining"])
    current_process["remaining"] -= run_time
    clock += run_time

    print(f"{clock} \t {current_process['pid']} \t {current_process['remaining']} \t {queue}")


    if current_process["remaining"] == 0:
        current_process["completion"] = clock 
    else:
        queue.append(current_index)

for p in processes:
    p["TAT"] = p["completion"] - p["arrival"]

    p["WT"] = p["TAT"] - p["burst"]


average_TAT = sum(p["TAT"] for p in processes) / len(processes)
average_WT = sum(p["WT"] for p in processes) / len(processes)


print("PID\tArrival\tBurst\tCompletion\tTAT\tWT")
for p in processes:
    print(f"{p['pid']}\t{p['arrival']}\t{p['burst']}\t{p['completion']}\t\t{p['TAT']}\t{p['WT']}")

print(f"\nAverage TAT: {average_TAT}")
print(f"Average WT: {average_WT}")
