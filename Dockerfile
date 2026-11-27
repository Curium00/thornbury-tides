FROM python:3.12-slim
WORKDIR /app
COPY thornbury ./thornbury
COPY data ./data
EXPOSE 8080
USER nobody
CMD ["python", "-m", "thornbury.app"]
