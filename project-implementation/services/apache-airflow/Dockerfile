FROM apache/airflow:3.4.1-python3.14
USER root
RUN apt-get update \
  && apt-get install -y --no-install-recommends build-essential libkrb5-dev \
  && rm -rf /var/lib/apt/lists/*
COPY ./config/requirements.txt /requirements.txt
USER airflow
RUN curl -fsSL "https://raw.githubusercontent.com/apache/airflow/constraints-${AIRFLOW_VERSION}/constraints-3.14.txt" \
    | grep -v '^pyspark-client==' > /tmp/constraints.txt \
  && pip install --no-cache-dir "apache-airflow==${AIRFLOW_VERSION}" -r /requirements.txt --constraint /tmp/constraints.txt \
  && rm /tmp/constraints.txt
