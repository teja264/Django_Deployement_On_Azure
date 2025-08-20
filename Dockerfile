FROM python:3
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
WORKDIR /devsearch
# COPY requirements.txt /code/
COPY . /devsearch/
RUN pip install -r requirements.txt