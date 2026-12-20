FROM python:3.14-slim
WORKDIR /app
COPY config/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY source/ ./
CMD ["fastapi", "run", "app.py", "--host", "0.0.0.0", "--port", "8000"]