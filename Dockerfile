FROM python:3.12-slim
WORKDIR /app
COPY thornbury ./thornbury
COPY data ./data
ARG GIT_COMMIT=dev
ENV GIT_COMMIT=$GIT_COMMIT
EXPOSE 8080
USER nobody
CMD ["python", "-m", "thornbury.app"]
