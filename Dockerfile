FROM python:3.11-slim

WORKDIR /app

COPY data/ /data/
COPY validate.py .

RUN python validate.py

CMD ["echo", "Image is ready for use!"]
