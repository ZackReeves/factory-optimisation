from ortools.sat.python import cp_model

def extract_solution(solver, model_data):
    assign_vars = model_data["assign_vars"]
    start_vars = model_data["start_vars"]
    end_vars = model_data["end_vars"]

    schedule = []

    for (job, machine), assign_var in assign_vars.items():
        if solver.Value(assign_var) == 1:
            start_time = solver.Value(start_vars[(job, machine)])
            end_time = solver.Value(end_vars[(job, machine)])
            schedule.append({
                "job_id": job,
                "machine_id": machine,
                "start_time": start_time,
                "end_time": end_time
            })
    
    return sorted(schedule, key=lambda x: x["start_time"])