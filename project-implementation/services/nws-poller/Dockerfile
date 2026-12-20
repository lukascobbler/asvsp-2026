FROM python:3.14-slim
RUN useradd --create-home --uid 1000 poller
WORKDIR /app
COPY config/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
USER poller