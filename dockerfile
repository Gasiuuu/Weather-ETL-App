FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY Main.py .
COPY WeatherService.py .

CMD ["python", "Main.py"]