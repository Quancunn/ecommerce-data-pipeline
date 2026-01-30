from prefect import flow, task
from pipelines.load_raw import load as load_raw
from pipelines.transform import rebuild_marts
from pipelines.checks import run_checks

@task(retries=2, retry_delay_seconds=5)
def t_load(seed):
    load_raw(seed=seed)

@task
def t_transform():
    rebuild_marts()

@task
def t_checks():
    return run_checks()

@flow(name="ecommerce-elt-pipeline", validate_parameters=False)
def ecommerce_pipeline(seed=42):
    t_load(seed)
    t_transform()
    checks = t_checks()
    return checks

if __name__ == "__main__":
    ecommerce_pipeline(seed=42)
