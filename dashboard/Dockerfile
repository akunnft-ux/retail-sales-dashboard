FROM python:3.11

WORKDIR /app

COPY app.py .

RUN pip install --no-cache-dir streamlit pandas sqlalchemy psycopg2-binary plotly

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0"]
