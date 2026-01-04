import { useState, useRef, useEffect } from 'react'
import axios from 'axios'
import { Mic, Square, Upload, FileText, Download, Loader2 } from 'lucide-react'
import './App.css'

function App() {
  const [text, setText] = useState('')
  const [isRecording, setIsRecording] = useState(false)
  const [isProcessing, setIsProcessing] = useState(false)
  const [error, setError] = useState('')
  const recognitionRef = useRef(null)

  useEffect(() => {
    if ('webkitSpeechRecognition' in window) {
      const recognition = new window.webkitSpeechRecognition()
      recognition.continuous = true
      recognition.interimResults = true

      recognition.onresult = (event) => {
        let finalTranscript = ''
        for (let i = event.resultIndex; i < event.results.length; ++i) {
          if (event.results[i].isFinal) {
            finalTranscript += event.results[i][0].transcript + ' '
          }
        }
        if (finalTranscript) {
          setText(prev => prev + finalTranscript)
        }
      }

      recognition.onerror = (event) => {
        console.error("Speech recognition error", event.error)
        setError('Microphone error: ' + event.error)
        setIsRecording(false)
      }

      recognition.onend = () => {
        setIsRecording(false)
      }

      recognitionRef.current = recognition
    } else {
      setError('Web Speech API is not supported in this browser.')
    }
  }, [])

  const toggleRecording = () => {
    if (isRecording) {
      recognitionRef.current?.stop()
      setIsRecording(false)
    } else {
      setError('')
      recognitionRef.current?.start()
      setIsRecording(true)
    }
  }

  const handleFileUpload = async (e) => {
    const file = e.target.files[0]
    if (!file) return

    setIsProcessing(true)
    setError('')

    const formData = new FormData()
    formData.append('file', file)

    try {
      const response = await axios.post(`${import.meta.env.VITE_API_URL}/transcribe`, formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      })
      setText(prev => prev + (prev ? '\n\n' : '') + response.data.text)
    } catch (err) {
      setError(err.response?.data?.error || 'Failed to transcribe file.')
    } finally {
      setIsProcessing(false)
    }
  }

  const downloadPDF = async () => {
    if (!text) return
    try {
      const response = await axios.post(`${import.meta.env.VITE_API_URL}/generate-pdf`, { text }, {
        responseType: 'blob'
      })
      const url = window.URL.createObjectURL(new Blob([response.data]))
      const link = document.createElement('a')
      link.href = url
      link.setAttribute('download', 'transcript.pdf')
      document.body.appendChild(link)
      link.click()
    } catch (err) {
      setError('Failed to generate PDF.')
    }
  }

  return (
    <div className="container">
      <header>
        <h1>Voice to Text Converter</h1>
        <p>Record voice or upload audio/video files to transcribe.</p>
      </header>

      <div className="main-content">
        <div className="controls">
          <div className="record-section">
            <button
              onClick={toggleRecording}
              className={`btn-record ${isRecording ? 'recording' : ''}`}
              disabled={!!error && error.includes('not supported')}
            >
              {isRecording ? <Square size={20} /> : <Mic size={20} />}
              {isRecording ? 'Stop Recording' : 'Start Recording'}
            </button>
            {isRecording && <span className="puse-indicator">Listening...</span>}
          </div>

          <div className="upload-section">
            <label className="btn-upload">
              {isProcessing ? <Loader2 className="spin" size={20} /> : <Upload size={20} />}
              <span>Upload MP3/MP4</span>
              <input type="file" accept=".mp3,.mp4,.wav,.m4a" onChange={handleFileUpload} disabled={isProcessing} hidden />
            </label>
          </div>
        </div>

        {error && <div className="error-message">{error}</div>}

        <div className="text-area-container">
          <textarea
            value={text}
            onChange={(e) => setText(e.target.value)}
            placeholder="Transcript will appear here..."
          />
        </div>

        <div className="actions">
          <button onClick={downloadPDF} className="btn-download" disabled={!text}>
            <Download size={20} />
            Download PDF
          </button>
        </div>
      </div>
    </div>
  )
}

export default App
