# Multi-stage build: keeps the final image small by separating
# dependency installation from the runtime image.

# ---------------------------------------------------------------------------
# Stage 1 — builder: installs dependencies into an isolated layer
# ---------------------------------------------------------------------------
FROM python:3.12-slim AS builder

WORKDIR /app

# Install pip-tools to resolve dependencies reproducibly
RUN pip install --no-cache-dir pip==24.0

# Copy only the dependency manifest first — this layer is cached by Docker
# and only invalidated when pyproject.toml changes, not on every code change.
COPY pyproject.toml .

# Install runtime dependencies into a prefix folder we can copy later
RUN pip install --no-cache-dir --prefix=/install .

# ---------------------------------------------------------------------------
# Stage 2 — runtime: lean image with only what is needed to run
# ---------------------------------------------------------------------------
FROM python:3.12-slim AS runtime

WORKDIR /app

# Copy installed packages from the builder stage
COPY --from=builder /install /usr/local

# Copy the shared/ package so services can import from it.
# In development this is overridden by a bind mount (docker-compose.dev.yml).
COPY shared/ ./shared/

# Copy the service source code
COPY app/ ./app/

# Do not run as root — create a dedicated non-root user
RUN adduser --disabled-password --gecos "" appuser
USER appuser

# Expose the internal service port (mapped to host in docker-compose.yml)
EXPOSE 8080

# Start the service — uvicorn runs the FastAPI app factory
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]