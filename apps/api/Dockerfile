FROM node:22-alpine
WORKDIR /repo
COPY package.json ./
COPY package-lock.json ./
COPY apps/api/package.json ./apps/api/package.json
COPY apps/web/package.json ./apps/web/package.json
RUN npm ci --workspace apps/api
COPY apps/api ./apps/api
RUN npm --workspace apps/api test && npm --workspace apps/api run build && chown -R node:node /repo
USER node
EXPOSE 4000
CMD ["npm","--workspace","apps/api","start"]
