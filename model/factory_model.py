from ortools.sat.python import cp_model

def build_factory_model(jobs_df, machines_df):
    model = cp_model.CpModel()

    jobs = jobs_df["job_id"].tolist()
    machines = machines_df["machine_id"].tolist()

    horizon = sum(jobs_df["duration"])

    # Decision variables
    start_vars = {}
    end_vars = {}
    interval_vars = {}
    assign_vars = {}

    for _, row in jobs_df.iterrows():
        job = row["job_id"]
        duration = row["duration"]
        compatible_machines = row["compatible_machines"]

        for machine_id in compatible_machines:
            start = model.NewIntVar(0, horizon, f"start_{job}_{machine_id}")
            end = model.NewIntVar(0, horizon, f"end_{job}_{machine_id}")
            assign = model.NewBoolVar(f"assign_{job}_{machine_id}")

            interval = model.NewOptionalIntervalVar(
                start,
                duration,
                end,
                assign,
                f"interval_{job}_{machine_id}"
            )

            start_vars[(job, machine_id)] = start
            end_vars[(job, machine_id)] = end
            interval_vars[(job, machine_id)] = interval
            assign_vars[(job, machine_id)] = assign

        model.Add(sum(assign_vars[(job, m)] for m in compatible_machines) == 1)

    for machine in machines:
        machine_intervals = []
        
        for _,row in jobs_df.iterrows():
            job = row["job_id"]
            if machine in row["compatible_machines"]:
                machine_intervals.append(interval_vars[(job, machine)])
        if machine_intervals:
            model.AddNoOverlap(machine_intervals)

    makespan = model.NewIntVar(0, horizon, "makespan")

    for _, row in jobs_df.iterrows():
        job = row["job_id"]
        compatible_machines = row["compatible_machines"]

        job_end = model.NewIntVar(0, horizon, f"job_end_{job}")

        model.AddMaxEquality(job_end, [end_vars[(job, m)] for m in compatible_machines])
        model.Add(makespan >= job_end)
    
    model.Minimize(makespan)

    return model, {
        "start_vars": start_vars,
        "end_vars": end_vars,
        "assign_vars": assign_vars,
        "makespan": makespan
        }
