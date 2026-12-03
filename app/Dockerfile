FROM python:3.12-alpine
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PORT=8094
WORKDIR /app
COPY server.py .
USER 10001:10001
EXPOSE 8094
HEALTHCHECK --interval=10s --timeout=3s --start-period=5s --retries=3 CMD python -c "from urllib.request import urlopen; urlopen('http://127.0.0.1:8094/healthz', timeout=2)"
CMD ["python", "server.py"]
