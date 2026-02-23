FROM ubuntu:22.04

RUN apt-get update && apt-get install -y lsof python3 && rm -rf /var/lib/apt/lists/*

COPY . /app/
WORKDIR /app

RUN chmod +x entrypoint.sh

CMD ["/app/entrypoint.sh"]
