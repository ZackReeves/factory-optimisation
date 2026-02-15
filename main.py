import logging
from utils.logging_config import configure_logging
from pipeline.load_data import load_jobs, load_machines
from pipeline.visualise import plot_gantt
from model.factory_model import build_factory_model
from model.validation import validate_schedule
from solver.run_solver import solve_model
from solver.extract_solution import extract_solution
from ortools.sat.python import cp_model

logger = logging.getLogger(__name__)

def main():
    configure_logging()

    logger.info("Loading data...")
    jobs = load_jobs("data/jobs.csv")
    machines = load_machines("data/machines.csv")

    logger.info("Building model...")
    model, model_data = build_factory_model(jobs, machines)

    logger.info("Solving model...")
    solver, status = solve_model(model)

    if status in [cp_model.OPTIMAL, cp_model.FEASIBLE]:

        logger.info("Solution found.")
        logger.info(f"Objective value (makespan): {solver.ObjectiveValue()}")

        schedule = extract_solution(solver, model_data)

        if validate_schedule(schedule):
            logger.info("Schedule is valid.")

            logger.info("Saving Gantt chart...")
            plot_gantt(schedule)
    else:
        logger.warning("No solution found.")

if __name__ == "__main__":
    main()