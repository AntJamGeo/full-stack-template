FROM oven/bun:1 AS base

WORKDIR /app

COPY package.json bun.lock ./
RUN bun install --frozen-lockfile

COPY . .


FROM base AS dev

EXPOSE 5173

CMD ["sh", "-c", \
     "bun install --frozen-lockfile && bun prune && exec bun --bun run dev"]


FROM base AS build

ARG VITE_API_BASE_URL

RUN bun run --bun build


FROM nginx:stable-alpine AS prod

COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/dist /usr/share/nginx/html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
