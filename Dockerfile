FROM python:3.10.6

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

RUN mkdir app
RUN mkdir app/handlers && \
    mkdir app/domain && \
    mkdir app/repositories && \
    mkdir app/service

RUN apt-get update

COPY req.txt /
RUN pip install --upgrade pip && \
    pip install --upgrade pip setuptools wheel && \
    pip install -r req.txt

COPY ./src/domain/ /app/domain
COPY ./src/handlers/ /app/handlers
COPY ./src/repositories/ /app/repositories
COPY ./src/service/ /app/service
COPY ./src/infrastructure/ /app/infrastructure
COPY ./src/*.py /app
ENTRYPOINT ["python3", "/app/main.py"]