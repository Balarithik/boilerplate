# Generic production-oriented Python API example. Adapt to selected profile.
FROM python:3.12-slim AS runtime
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
RUN groupadd --system app && useradd --system --gid app app
COPY backend/requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt
COPY backend/ /app/
USER app
EXPOSE 8000
# Replace with the selected backend's actual command and health endpoint.
CMD ["python", "-m", "http.server", "8000"]
