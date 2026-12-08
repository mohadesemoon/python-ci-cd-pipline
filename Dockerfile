FROM python:3.12-slim
LABEL org.opencotainers.image.source="https://github.com/mohadesemoon/python-ci-cd-pipline"
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
RUN useradd --system --create-home appuser
COPY app/ ./app/
USER appuser
ENTRYPOINT ["python", "-m", "app.counter"]