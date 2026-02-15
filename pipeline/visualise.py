import matplotlib.pyplot as plt

def plot_gantt(schedule, output_path="schedule_gantt.png"):
    fig, ax = plt.subplots()

    machines = sorted(set(entry["machine_id"] for entry in schedule))
    machine_to_y = {machine:i for i, machine in enumerate(machines)}

    for entry in schedule:
        y = machine_to_y[entry["machine_id"]]
        ax.barh(
            y, 
            entry["end_time"] - entry["start_time"], 
            left=entry["start_time"], 
            height=0.4, 
            align='center'
        )
        ax.text(
            entry["start_time"],
            y,
            entry["job_id"],
            va='center',
            ha='left',
        )
    
    ax.set_yticks(range(len(machines)))
    ax.set_yticklabels(machines)
    ax.set_xlabel("Time")
    ax.set_title("Factory Schedule")

    plt.tight_layout()
    plt.savefig(output_path)
    plt.close(fig)