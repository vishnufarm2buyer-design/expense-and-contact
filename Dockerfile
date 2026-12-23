FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

EXPOSE 4545

CMD ["streamlit","run","app.py","--server.address=0.0.0.0","--server.port=4545"]