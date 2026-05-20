FROM python

WORKDIR /app

COPY main.py .
COPY test_funzioni.py .

# oppure CMD
ENTRYPOINT ["python3", "main.py"]
