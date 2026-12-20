
FROM python:3.13

WORKDIR /app

RUN pip install --no-cache-dir streamlit pandas numpy scikit-learn sqlalchemy psycopg2-binary matplotlib seaborn

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "arayuz.py", "--server.address=0.0.0.0", "--server.port=8501"]
