FROM python:3.9.18-slim

WORKDIR /app
COPY . .

RUN pip install flask==2.3.2

CMD ["python", "app.py"]