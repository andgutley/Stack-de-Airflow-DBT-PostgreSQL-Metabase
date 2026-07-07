from datetime import datetime

from airflow import DAG
from airflow.operators.bash import BashOperator


with DAG(
    dag_id="medallion_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule_interval=None,
    catchup=False,
    tags=["medallion", "dbt", "openlibrary"],
) as dag:

    carga_continuada = BashOperator(
        task_id="carga_continuada",
        bash_command="python /opt/airflow/carga_continuada/ingesta_continuada.py",
    )

    dbt_staging = BashOperator(
        task_id="dbt_staging",
        bash_command="cd /opt/airflow/dbt && dbt run --profiles-dir . --select staging",
    )

    dbt_test = BashOperator(
        task_id="dbt_test",
        bash_command="cd /opt/airflow/dbt && dbt test --profiles-dir .",
    )

    dbt_marts = BashOperator(
        task_id="dbt_marts",
        bash_command="cd /opt/airflow/dbt && dbt run --profiles-dir . --select marts",
    )

    carga_continuada >> dbt_staging >> dbt_test >> dbt_marts
