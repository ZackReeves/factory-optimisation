import pandas as pd

def load_jobs(path: str) -> pd.DataFrame:
    """Load job data from a CSV file."""
    df = pd.read_csv(path)
    df["compatible_machines"] = df["compatible_machines"].apply(
        lambda x: x.split("|")
    )
    return df

def load_machines(path: str) -> pd.DataFrame:
    return pd.read_csv(path)