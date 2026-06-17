FROM python:3.12-slim

WORKDIR /app
COPY server.py .

ENV APP_VERSION=1.1.0
ENV APP_ENV=unknown
ENV DEBUG=false
ENV PORT=8080

EXPOSE 8080

CMD ["python", "server.py"]
