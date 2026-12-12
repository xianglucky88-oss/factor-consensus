FROM python:3.11.2-slim-bullseye
ENV PYTHONDONTWRITEBYTECODE=1
WORKDIR /project
COPY factor_consensus ./factor_consensus
COPY tests ./tests
CMD ["python", "-m", "unittest", "discover", "-s", "tests", "-v"]
