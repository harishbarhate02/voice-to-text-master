from flask import Flask, request, jsonify, send_file, render_template, make_response
from flask_cors import CORS
import os
import speech_recognition as sr
from pydub import AudioSegment
import io
from xhtml2pdf import pisa

app = Flask(__name__)

# Configure CORS with environment variable support
cors_origin = os.environ.get('CORS_ORIGIN', '*')
CORS(app, resources={r"/*": {"origins": cors_origin}})

# Ensure upload directory exists
UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/generate-pdf', methods=['POST'])
def generate_pdf():
    data = request.get_json()
    text = data.get('text', '')
    
    # Render HTML from template
    html = render_template('pdf_template.html', text=text)
    
    # Generate PDF in memory
    pdf = io.BytesIO()
    pisa_status = pisa.CreatePDF(html, dest=pdf)
    
    if pisa_status.err:
        return jsonify({'error': 'PDF generation failed'}), 500
        
    pdf.seek(0)
    
    return send_file(
        pdf,
        as_attachment=True,
        download_name='transcript.pdf',
        mimetype='application/pdf'
    )

@app.route('/transcribe', methods=['POST'])
def transcribe():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
        
    if file:
        filename = file.filename
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Convert to WAV if needed
        wav_path = filepath
        if not filename.lower().endswith('.wav'):
            # Basic conversion attempt given available file
            # Note: This requires ffmpeg installed on user system
            try:
                audio = AudioSegment.from_file(filepath)
                wav_path = os.path.join(app.config['UPLOAD_FOLDER'], 'converted.wav')
                audio.export(wav_path, format="wav")
            except Exception as e:
                return jsonify({'error': f'Conversion failed: {str(e)}'}), 500

        # Transcribe
        recognizer = sr.Recognizer()
        try:
            with sr.AudioFile(wav_path) as source:
                audio_data = recognizer.record(source)
                text = recognizer.recognize_google(audio_data)
                
            # Cleanup
            if os.path.exists(filepath):
                os.remove(filepath)
            if os.path.exists(wav_path) and wav_path != filepath:
                os.remove(wav_path)
                
            return jsonify({'text': text})
            
        except sr.UnknownValueError:
            return jsonify({'error': 'Speech not recognized'}), 400
        except sr.RequestError as e:
            return jsonify({'error': f'API unavailable: {str(e)}'}), 503
        except Exception as e:
             return jsonify({'error': f'Transcription failed: {str(e)}'}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
