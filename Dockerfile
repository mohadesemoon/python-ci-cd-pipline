FROM python:3.12-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
RUN useradd --system --create-home appuser
COPY app/ ./app/
USER appuser
ENTRYPOINT ["python", "-m", "app.counter"]