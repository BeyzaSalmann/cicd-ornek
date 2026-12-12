FROM python:3.12-slim
WORKDIR /uygulama
COPY app/ app/
CMD ["python", "-m", "app.main"]
