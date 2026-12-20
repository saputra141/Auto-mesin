FROM python:3.11-slim
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg fonts-dejavu-core && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY engine/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY engine/server.py .
ENV AUTO_MESIN_HOME=/data
ENV MCP_HOST=0.0.0.0
ENV MCP_PORT=8000
VOLUME ["/data"]
EXPOSE 8000
CMD ["python", "server.py"]
