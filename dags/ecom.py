from airflow.decorators import dag
from airflow.operators.empty import EmptyOperator
from pendulum import datetime, duration
from include.datasets import DATASET_COCKTAIL

# using parameters catchup=False, if you don't want to end up with many runnings instances of your DAG
@dag(
    start_date=datetime(2025, 1, 1), 
    schedule=[DATASET_COCKTAIL],
    catchup=False,
    description='This DAG processes e-commerce data.',
    tags=['ecom', 'team-a'],
    default_args={"retries": 2},
    dagrun_timeout=duration(minutes=20), # If more than 20 minutes dag automatically fails
    max_consecutive_failed_dag_runs=2, # If 2 consecutive dag runs fail, the dag is paused
)
def ecom():

    ta = EmptyOperator(task_id='ta')
    
ecom()
