FROM python:3.12-slim
LABEL maintainer="feba@github.com" version="1.0"
WORKDIR /app

COPY . .

RUN pip install -r requirements.txt
RUN mkdir -p /app/log
RUN touch /app/logs/output.log
