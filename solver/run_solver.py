from ortools.sat.python import cp_model
import logging

logger = logging.getLogger(__name__)

def solve_model(model, time_limit=10):
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit
    solver.parameters.num_search_workers = 8

    status = solver.Solve(model)

    logger.info(f"Solver status: {solver.StatusName(status)}")
    logger.info(f"Solver time: {solver.WallTime():.3f} seconds")
    logger.info(f"Number of conflicts: {solver.NumConflicts()}")
    logger.info(f"Number of branches: {solver.NumBranches()}")

    if status == cp_model.OPTIMAL:
        logger.info("Optimal solution found.")
    elif status == cp_model.FEASIBLE:
        logger.info("Feasible solution found.")
    elif status == cp_model.INFEASIBLE:
        logger.error("Model is infeasible.")
    elif status == cp_model.MODEL_INVALID:
        logger.error("Model is invalid.")

    return solver, status
