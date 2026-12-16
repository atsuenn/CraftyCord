FROM python:3.11-slim

WORKDIR /app
    
COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV DISCORD_TOKEN=YOUR_TOKEN_HERE
RUN mkdir -p data && printf 'DISCORD_TOKEN=%s\n' "$DISCORD_TOKEN" > data/.env

CMD ["python3", "-u", "main.py"]