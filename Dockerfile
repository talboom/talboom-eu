FROM node:26-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build
# This container runs no PHP, and must not serve the source of it.
RUN rm dist/analytics.php

FROM nginx:stable-alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=builder /app/dist /usr/share/nginx/html
# The commit, which /health answers with (infra/scripts/release.sh).
ARG APP_VERSION=dev
RUN printf '{"version":"%s"}\n' "$APP_VERSION" > /usr/share/nginx/html/health.json
EXPOSE 8080
