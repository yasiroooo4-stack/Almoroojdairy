import { useEffect, useState } from 'react'
import { Container, Typography } from '@mui/material'

function App() {
  const [status, setStatus] = useState('...')
  useEffect(() => {
    fetch('http://localhost:8000/health')
      .then(r => r.json())
      .then(d => setStatus(d.status ?? 'unknown'))
      .catch(() => setStatus('backend unavailable'))
  }, [])

  return (
    <Container sx={{ mt: 4 }}>
      <Typography variant="h4" gutterBottom>
        Almorooj Dairy Dashboard
      </Typography>
      <Typography>Backend status: {status}</Typography>
    </Container>
  )
}

export default App
