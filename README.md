# Factory Job Scheduling Optimisation (LP)

A linear programming model for multi-machine job scheduling built using Google OR-Tools.

This project demonstrates:
- Mathematical optimisation modelling
- Resource-constrained scheduling
- Clean project architecture
- Reproducible experiment outputs
- Engineering-grade logging and diagnostics

---

## 🚀 Overview

This project solves a simplified factory scheduling problem:

- Multiple jobs
- Multiple machines
- Each job requires exactly one machine
- Machines can process only one job at a time
- Objective: Minimise total makespan (completion time)

The model is formulated as a Mixed Integer Linear Program (MILP).

---

## 🧠 Mathematical Model

### Decision Variables

For each job `j`:

- `start_j`: start time (continuous ≥ 0)
- `end_j`: end time
- Binary ordering variables to prevent overlap on the same machine

---

### Objective

Minimise:
`Makespan = max(end_j for all jobs j)`

---

### Constraints

1. Duration constraint:
`end_j = start_j + duration_j`

2. No-overlap constraint (for jobs on same machine):

    For jobs i and k:

    start_i >= end_k OR start_k >= end_i`

Implemented using big-M formulation with binary variables.

3. Makespan constraint:
`makespan >= end_j ∀ j`

---

## 📂 Project Structure
```
factory-optimisation/
│
├── main.py
├── data
│ └── jobs.csv
│ └── machines.py
├── model/
│ └── factory_model.py
│ └── validation.py
├── pipeline/
│ └── load_data.py
│ └── visualise.py
├── solver/
│ └── extract_solution.py
│ └── run_solver.py
├── tests/
│ └── test_schedule.png
├── utils/
│ └── logging_config.png
└── README.md
```

---

## 📊 Output

Running the model produces:

- Solver status
- Objective value
- Structured schedule data
- Gantt chart saved as `schedule.png`

---

## ▶️ Running

'python main.py'

or testing:

'python -m pytest tests/`

---

## 🧪 Future Improvements

- Precedence constraints between jobs
- Machine capacity limits
- Power/energy constraints
- Scenario generation & Monte Carlo runs
- Heuristic comparison
- CP-SAT reformulation
- Interactive dashboard

---

## 📌 Why This Project?

This project showcases:

- Applied operations research
- Industrial scheduling knowledge
- Clean software structure
- Reproducible optimisation workflows
- Engineering-focused problem solving