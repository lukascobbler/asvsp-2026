from datetime import datetime

from airflow.sdk import DAG, chain, task
from example.buckets import count_buckets

with DAG(
    dag_id="example_run",
    schedule=None,
    catchup=False,
    is_paused_upon_creation=False,
):
    chain(task(count_buckets)())
