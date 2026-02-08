FROM apache/airflow:2.5.0-python3.10

USER root

RUN apt-get update && apt-get install -y \
    build-essential \
    && apt-get clean

USER airflow

COPY requirements.txt /requirements.txt
RUN pip install --no-cache-dir -r /requirements.txt
