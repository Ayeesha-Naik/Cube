FROM python:3.11-slim
WORKDIR /ESA
COPY . .
# FIXED entrypoint (never replaced)
ENTRYPOINT ["python", "Program.py"]