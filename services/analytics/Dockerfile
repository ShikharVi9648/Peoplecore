FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY services/analytics/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt && useradd --create-home appuser
COPY services/analytics/app ./app
COPY services/analytics/test* ./tests/
RUN python -m unittest discover -s tests -p '*unittest.py'
USER appuser
EXPOSE 8002
CMD ["uvicorn","app.main:app","--host","0.0.0.0","--port","8002"]
