# 🐳 OmniAtlas-X — one-file engine, zero runtime dependencies.
FROM python:3.12-slim

WORKDIR /app
COPY main.py .

# Default run: print the verified counts and the CHECKS receipt.
CMD ["sh", "-c", "python main.py stats && python main.py verify"]
