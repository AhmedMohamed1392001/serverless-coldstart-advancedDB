# everything needed to check and rerun the experiments
#   docker build -t coldstart .
#   docker run --rm coldstart               # make reproduce, about 1 min
#   docker run --rm coldstart make smoke    # build, tests and a short run, about 6 min
# timings inside a container are only rough, use bare-metal linux for real numbers
FROM python:3.13-slim
RUN apt-get update && apt-get install -y --no-install-recommends build-essential make git curl unzip \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /artifact
COPY requirements-lock.txt .
RUN pip install --no-cache-dir -r requirements-lock.txt
COPY . .
RUN python3 -c "import sys; sys.path.insert(0, 'native'); import duckdb_lib; duckdb_lib.ensure_lib()"
CMD ["make", "reproduce"]
