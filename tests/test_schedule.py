from model.validation import validate_schedule

def test_no_overlap():
    schedule = [
        {"job_id": 1, "machine_id": "A", "start_time": 0, "end_time": 5},
        {"job_id": 2, "machine_id": "A", "start_time": 5, "end_time": 10},
        {"job_id": 3, "machine_id": "B", "start_time": 0, "end_time": 5},
    ]
    assert validate_schedule(schedule) == True

def test_overlap_schedule():
    schedule = [
        {"job_id": 1, "machine_id": "A", "start_time": 0, "end_time": 5},
        {"job_id": 2, "machine_id": "A", "start_time": 4, "end_time": 10},
        {"job_id": 3, "machine_id": "B", "start_time": 0, "end_time": 5},
    ]
    assert validate_schedule(schedule) == False