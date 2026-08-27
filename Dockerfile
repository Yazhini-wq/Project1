# Official Playwright image already ships with browsers + OS deps installed,
# which keeps the image simple and the CI/local build fast and reproducible.
FROM mcr.microsoft.com/playwright/python:v1.49.0-jammy

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Default command runs the full suite; override at `docker run` time
# to target a subset, e.g. `docker run <image> pytest tests/test_login.py`.
CMD ["pytest", "--tracing=retain-on-failure"]
