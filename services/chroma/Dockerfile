FROM python:3.11-slim
WORKDIR /app/services/chroma
COPY services/api/embedding-requirements.txt /app/services/api/
COPY services/chroma/ ./
RUN pip install --no-cache-dir -r requirements.txt
CMD ["python", "index_chroma_service.py"]
