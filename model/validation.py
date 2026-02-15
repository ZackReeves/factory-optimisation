def validate_schedule(schedule):
    machine_usage = {}

    for entry in schedule:
        machine = entry["machine_id"]
        start_time = entry["start_time"]
        end_time = entry["end_time"]

        if machine not in machine_usage:
            machine_usage[machine] = []

        machine_usage[machine].append((start_time, end_time))
    
    for machin, intervals in machine_usage.items():
        intervals.sort(key=lambda x: x[0])  # Sort by start time

        for i in range(1, len(intervals)):
            prev_end = intervals[i-1][1]
            current_start = intervals[i][0]

            if current_start < prev_end:
                return False
    return True