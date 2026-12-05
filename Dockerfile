FROM python:3.12-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
RUN useradd --system --create-home appuser
COPY python-ci-cd-pipline ./python-ci-cd-pipline/
USER appuser
ENTRYPOINT ["python", "-m", "counter.py"]