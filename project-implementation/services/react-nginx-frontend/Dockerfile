FROM node:26.15.1-alpine AS build
WORKDIR /app
COPY source/package*.json ./
RUN npm install
COPY source/ ./
RUN npm run build

FROM nginx:1.30.9-alpine
COPY config/nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/dist /usr/share/nginx/html