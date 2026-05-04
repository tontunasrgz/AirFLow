from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator

def saludar():
    print("Hola desde Airflow en OpenShift!")

with DAG(
    dag_id="mi_primer_dag",
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False,
) as dag:
    tarea = PythonOperator(
        task_id="saludar",
        python_callable=saludar,
    )
