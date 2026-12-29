FROM python:3.12-slim
WORKDIR /app
COPY . .
ENV API_HOST=0.0.0.0
CMD ["python", "-m", "btp.api"]
