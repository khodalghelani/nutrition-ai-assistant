FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir --upgrade pip && pip install --no-cache-dir -r requirements.txt

COPY app.py ./
COPY src ./src
COPY chroma ./chroma

ENV PYTHONUNBUFFERED=1
EXPOSE 10000

CMD ["chainlit", "run", "app.py", "--host", "0.0.0.0", "--port", "10000"]
