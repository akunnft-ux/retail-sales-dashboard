FROM python:3.11

WORKDIR /app

COPY process.py .

RUN pip install --no-cache-dir pandas sqlalchemy psycopg2-binary

CMD ["python", "process.py"]
