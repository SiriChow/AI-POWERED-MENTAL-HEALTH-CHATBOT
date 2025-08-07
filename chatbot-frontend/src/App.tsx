import { useState } from 'react';
import { Box, Container, Typography, Paper } from '@mui/material';
import ChatInterface from './components/ChatInterface';

function App() {
  return (
    <Container maxWidth="md" sx={{ height: '100vh', py: 4 }}>
      <Box sx={{ height: '100%', display: 'flex', flexDirection: 'column' }}>
        <Typography variant="h4" component="h1" gutterBottom align="center" sx={{ mb: 4 }}>
          Mental Health Chatbot
        </Typography>
        <Paper 
          elevation={3} 
          sx={{ 
            flex: 1, 
            display: 'flex', 
            flexDirection: 'column',
            overflow: 'hidden',
            borderRadius: 2
          }}
        >
          <ChatInterface />
        </Paper>
      </Box>
    </Container>
  );
}

export default App; 