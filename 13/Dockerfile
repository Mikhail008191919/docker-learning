FROM python:3
RUN apt-get update && apt-get install -y iproute2 iputils-ping && rm -rf /var/lib/apt/lists/*
WORKDIR /
COPY app.py app.py
CMD ["python", "app.py"]
