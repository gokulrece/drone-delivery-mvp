# -----------------------------
# 1️⃣ Build Stage
# -----------------------------
FROM node:18 AS builder

WORKDIR /app

# Copy package files
COPY package.json package-lock.json* yarn.lock* ./

# Install dependencies
RUN npm install

# Copy application source
COPY . .

# Build Vite production bundle
RUN npm run build


# -----------------------------
# 2️⃣ Production Stage (Nginx)
# -----------------------------
FROM nginx:1.25

# Copy Vite dist folder to nginx
COPY --from=builder /app/dist /usr/share/nginx/html

# Expose the frontend port
EXPOSE 3000

# Force nginx to stay running
CMD ["nginx", "-g", "daemon off;"]
