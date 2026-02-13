# Use official Node.js LTS (Long Term Support) image
FROM node:18-alpine

# Set working directory
WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm ci --only=production

# Copy application code
COPY . .

# Expose port 4567
EXPOSE 4567

# Set environment variable for port
ENV PORT=4567

# Run the application
CMD ["node", "index.js"]
