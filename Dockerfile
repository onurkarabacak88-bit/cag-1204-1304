FROM node:20-bookworm-slim AS frontend
WORKDIR /app
COPY package.json ./
RUN NODE_ENV=development npm install
COPY index.html vite.config.js ./
COPY src ./src
RUN npm run build && test -f static/index.html

FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY --from=frontend /app/static ./static
COPY main.py ./
COPY cekirdek ./cekirdek
COPY arayuz ./arayuz
COPY prototip ./prototip
ENV PORT=8080
EXPOSE 8080
CMD ["sh", "-c", "exec uvicorn main:app --host 0.0.0.0 --port ${PORT}"]
