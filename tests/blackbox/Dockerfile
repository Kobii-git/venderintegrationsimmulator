FROM python:3.12-slim
RUN apt-get update \
    && apt-get install -y --no-install-recommends openssl \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --no-create-home --uid 1000 receiver \
    && mkdir -p /certs \
    && openssl req -x509 -newkey rsa:2048 -nodes -days 2 \
       -subj "/CN=receiver" \
       -keyout /certs/server.key -out /certs/server.crt \
    && chown receiver /certs/server.key
COPY receiver.py /receiver.py
USER receiver
CMD ["python", "/receiver.py"]
