# Voice to Text Converter

A full-stack application for converting voice and audio/video files to text, with PDF export functionality.

## Features

- 🎤 Live voice recording and transcription
- 📁 Upload MP3/MP4/WAV audio files for transcription
- 📄 Export transcripts to PDF
- 🌐 Modern React frontend with Flask backend

## Tech Stack

- **Frontend**: React + Vite
- **Backend**: Flask + SpeechRecognition
- **PDF Generation**: xhtml2pdf

## Local Development

### Backend Setup

```bash
cd backend
pip install -r requirements.txt
python app.py
```

The backend will run on `http://localhost:5000`

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

The frontend will run on `http://localhost:5173`

## Environment Variables

### Backend (.env)
```
CORS_ORIGIN=http://localhost:5173
PORT=5000
```

### Frontend (.env)
```
VITE_API_URL=http://localhost:5000
```

## Deployment

This application is ready to deploy to:
- **Frontend**: Vercel, Netlify, or similar
- **Backend**: Render, Railway, or similar

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed deployment instructions.

## Requirements

- Python 3.12+
- Node.js 18+
- ffmpeg (for audio conversion)
