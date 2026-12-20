SELECT 'CREATE ROLE airflow LOGIN PASSWORD ''airflow'''
WHERE NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'airflow')\gexec

SELECT 'CREATE DATABASE airflow OWNER airflow'
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'airflow')\gexec

SELECT 'CREATE ROLE hive LOGIN PASSWORD ''hive'''
WHERE NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'hive')\gexec

SELECT 'CREATE DATABASE metastore OWNER hive'
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'metastore')\gexec
