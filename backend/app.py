from flask import Flask, request, jsonify, send_file, session, redirect, url_for
from flask_cors import CORS
import pandas as pd
import os
import requests
from PIL import Image, ImageDraw, ImageFont
import io
import base64
from datetime import datetime
import json
from dotenv import load_dotenv
from canva_api import CanvaAPI, generate_fallback_pin

load_dotenv()

app = Flask(__name__)
CORS(app)
app.secret_key = os.getenv('FLASK_SECRET_KEY', 'your-secret-key-change-this')

# Initialize Canva API
canva_api = CanvaAPI()

# Configuration
UPLOAD_FOLDER = 'uploads'
GENERATED_FOLDER = 'generated_pins'
ALLOWED_EXTENSIONS = {'xlsx', 'xls', 'csv'}

# Create directories if they don't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(GENERATED_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def create_pin_with_canva_or_fallback(title, background_color='#FF6B6B', text_color='#FFFFFF', access_token=None):
    """
    Create a pin using Canva API if available, otherwise use fallback method
    """
    try:
        # Try Canva API first if access token is available
        if access_token and canva_api.client_id:
            design = canva_api.create_design(access_token, title, background_color, text_color)
            export = canva_api.export_design(access_token, design['id'])
            
            # Wait for export to complete
            import time
            max_attempts = 30
            for attempt in range(max_attempts):
                status = canva_api.get_export_status(access_token, export['id'])
                if status['status'] == 'SUCCEEDED':
                    image_data = canva_api.download_export(access_token, export['id'])
                    return Image.open(io.BytesIO(image_data))
                elif status['status'] == 'FAILED':
                    break
                time.sleep(1)
            
            # If Canva export failed, fall back to PIL
            print("Canva API failed, using fallback method")
            return generate_fallback_pin(title, background_color, text_color)
        else:
            # No access token or Canva credentials, use fallback
            return generate_fallback_pin(title, background_color, text_color)
            
    except Exception as e:
        print(f"Canva API error: {e}, using fallback method")
        return generate_fallback_pin(title, background_color, text_color)

@app.route('/api/upload', methods=['POST'])
def upload_file():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if file and allowed_file(file.filename):
            # Save the file
            filename = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{file.filename}"
            filepath = os.path.join(UPLOAD_FOLDER, filename)
            file.save(filepath)
            
            # Process the Excel file
            try:
                if filename.endswith('.csv'):
                    df = pd.read_csv(filepath)
                else:
                    df = pd.read_excel(filepath)
                
                # Validate required columns
                required_columns = ['title', 'keywords', 'metadata', 'link']
                missing_columns = [col for col in required_columns if col not in df.columns]
                
                if missing_columns:
                    return jsonify({
                        'error': f'Missing required columns: {", ".join(missing_columns)}'
                    }), 400
                
                # Process each row
                generated_pins = []
                for index, row in df.iterrows():
                    title = str(row['title'])
                    keywords = str(row['keywords'])
                    metadata = str(row['metadata'])
                    link = str(row['link'])
                    
                    # Generate pin image (will use Canva API if available, otherwise fallback)
                    access_token = session.get('canva_access_token')
                    pin_image = create_pin_with_canva_or_fallback(title, access_token=access_token)
                    
                    # Save the generated pin
                    pin_filename = f"pin_{index}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
                    pin_path = os.path.join(GENERATED_FOLDER, pin_filename)
                    pin_image.save(pin_path)
                    
                    generated_pins.append({
                        'index': index,
                        'title': title,
                        'keywords': keywords,
                        'metadata': metadata,
                        'link': link,
                        'image_path': pin_path,
                        'filename': pin_filename
                    })
                
                return jsonify({
                    'success': True,
                    'message': f'Successfully processed {len(generated_pins)} pins',
                    'pins': generated_pins
                })
                
            except Exception as e:
                return jsonify({'error': f'Error processing file: {str(e)}'}), 500
        
        return jsonify({'error': 'Invalid file type'}), 400
        
    except Exception as e:
        return jsonify({'error': f'Upload failed: {str(e)}'}), 500

@app.route('/api/download/<filename>')
def download_file(filename):
    try:
        file_path = os.path.join(GENERATED_FOLDER, filename)
        if os.path.exists(file_path):
            return send_file(file_path, as_attachment=True)
        else:
            return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': f'Download failed: {str(e)}'}), 500

@app.route('/api/pins')
def get_generated_pins():
    try:
        pins = []
        for filename in os.listdir(GENERATED_FOLDER):
            if filename.endswith('.png'):
                file_path = os.path.join(GENERATED_FOLDER, filename)
                pins.append({
                    'filename': filename,
                    'path': file_path,
                    'created': os.path.getctime(file_path)
                })
        return jsonify({'pins': pins})
    except Exception as e:
        return jsonify({'error': f'Failed to get pins: {str(e)}'}), 500

@app.route('/api/canva/auth')
def canva_auth():
    """Initiate Canva OAuth flow"""
    try:
        auth_url, state = canva_api.get_auth_url()
        session['canva_state'] = state
        return jsonify({'auth_url': auth_url})
    except Exception as e:
        return jsonify({'error': f'Failed to initiate Canva auth: {str(e)}'}), 500

@app.route('/auth/canva/callback')
def canva_callback():
    """Handle Canva OAuth callback"""
    try:
        code = request.args.get('code')
        state = request.args.get('state')
        
        # Verify state
        if state != session.get('canva_state'):
            return jsonify({'error': 'Invalid state parameter'}), 400
        
        # Exchange code for token
        token_data = canva_api.exchange_code_for_token(code)
        
        # Store tokens in session
        session['canva_access_token'] = token_data['access_token']
        session['canva_refresh_token'] = token_data.get('refresh_token')
        
        # Redirect back to frontend
        return redirect('http://localhost:3000?canva_connected=true')
        
    except Exception as e:
        return jsonify({'error': f'Canva authentication failed: {str(e)}'}), 500

@app.route('/api/canva/status')
def canva_status():
    """Check Canva connection status"""
    access_token = session.get('canva_access_token')
    return jsonify({
        'connected': bool(access_token),
        'has_credentials': bool(canva_api.client_id)
    })

@app.route('/api/canva/disconnect', methods=['POST'])
def canva_disconnect():
    """Disconnect Canva integration"""
    session.pop('canva_access_token', None)
    session.pop('canva_refresh_token', None)
    return jsonify({'message': 'Canva disconnected successfully'})

@app.route('/api/health')
def health_check():
    return jsonify({'status': 'healthy', 'message': 'Pinterest Pin Generator API is running'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
