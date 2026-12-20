FROM apache/spark:4.1.4-scala2.13-java21-python3-r-ubuntu
USER root
COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /usr/local/bin/uv
COPY config/requirements.txt requirements.txt
ENV UV_PYTHON_INSTALL_DIR=/opt/python
RUN uv python install 3.14 \
  && ln -s "$(uv python find 3.14)" /usr/local/bin/python3 \
  && uv pip install --python /usr/local/bin/python3 --system --break-system-packages -r requirements.txt

# Knowledge of Iceberg
ADD --chmod=644 https://repo1.maven.org/maven2/org/apache/iceberg/iceberg-spark-runtime-4.1_2.13/1.12.0/iceberg-spark-runtime-4.1_2.13-1.12.0.jar /opt/spark/jars/

# Knowledge of Kafka across Spark Connect and Spark workers.
ADD --chmod=644 https://repo1.maven.org/maven2/org/apache/spark/spark-sql-kafka-0-10_2.13/4.1.4/spark-sql-kafka-0-10_2.13-4.1.4.jar /opt/spark/jars/
ADD --chmod=644 https://repo1.maven.org/maven2/org/apache/spark/spark-token-provider-kafka-0-10_2.13/4.1.4/spark-token-provider-kafka-0-10_2.13-4.1.4.jar /opt/spark/jars/
ADD --chmod=644 https://repo1.maven.org/maven2/org/apache/kafka/kafka-clients/3.9.1/kafka-clients-3.9.1.jar /opt/spark/jars/
ADD --chmod=644 https://repo1.maven.org/maven2/org/apache/commons/commons-pool2/2.12.1/commons-pool2-2.12.1.jar /opt/spark/jars/

# Knowledge of PostgreSQL Citus
ADD --chmod=644 https://jdbc.postgresql.org/download/postgresql-42.7.15.jar /opt/spark/jars/

USER spark
