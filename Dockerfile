FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

ENV JELLYFIN_URL=""
ENV LISTEN_PORT=8099

EXPOSE 8099

CMD ["gunicorn", "--bind", "0.0.0.0:8099", "--workers", "2", "--timeout", "10", "app:app"]
