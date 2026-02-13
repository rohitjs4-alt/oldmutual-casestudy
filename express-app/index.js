const express = require('express');
const app = express();
const PORT = process.env.PORT || 4567;

// Middleware
app.use(express.json());

// Health check endpoint
app.get('/health', (req, res) => {
  res.status(200).json({ 
    status: 'healthy',
    timestamp: new Date().toISOString(),
    uptime: process.uptime()
  });
});

// Root endpoint
app.get('/', (req, res) => {
  res.json({ 
    message: 'Old Mutual Express App - Running on Docker',
    version: '1.0.0',
    port: PORT
  });
});

// Example API endpoint
app.get('/api/info', (req, res) => {
  res.json({
    app: 'Old Mutual Case Study',
    environment: process.env.NODE_ENV || 'development',
    nodeVersion: process.version
  });
});

// Start server
app.listen(PORT, '0.0.0.0', () => {
  console.log(`Express app listening on port ${PORT}`);
  console.log(`Environment: ${process.env.NODE_ENV || 'development'}`);
});

// Graceful shutdown
process.on('SIGTERM', () => {
  console.log('SIGTERM signal received: closing HTTP server');
  process.exit(0);
});
