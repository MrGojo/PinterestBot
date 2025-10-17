import requests
import os
from urllib.parse import urlencode
import secrets
import base64
import hashlib
import json
from dotenv import load_dotenv

load_dotenv()

class CanvaAPI:
    def __init__(self):
        self.client_id = os.getenv('CANVA_CLIENT_ID')
        self.client_secret = os.getenv('CANVA_CLIENT_SECRET')
        self.redirect_uri = os.getenv('CANVA_REDIRECT_URI', 'http://localhost:5000/auth/canva/callback')
        self.base_url = 'https://api.canva.com'
        self.auth_url = 'https://www.canva.com/api/oauth/authorize'
        self.token_url = 'https://api.canva.com/api/oauth/token'
        
    def get_auth_url(self, state=None):
        """Generate authorization URL for OAuth flow"""
        if not state:
            state = secrets.token_urlsafe(32)
            
        params = {
            'client_id': self.client_id,
            'redirect_uri': self.redirect_uri,
            'response_type': 'code',
            'scope': 'design:content:write design:content:read',
            'state': state
        }
        
        return f"{self.auth_url}?{urlencode(params)}", state
    
    def exchange_code_for_token(self, code):
        """Exchange authorization code for access token"""
        data = {
            'grant_type': 'authorization_code',
            'client_id': self.client_id,
            'client_secret': self.client_secret,
            'redirect_uri': self.redirect_uri,
            'code': code
        }
        
        response = requests.post(self.token_url, data=data)
        
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Token exchange failed: {response.text}")
    
    def refresh_access_token(self, refresh_token):
        """Refresh access token using refresh token"""
        data = {
            'grant_type': 'refresh_token',
            'client_id': self.client_id,
            'client_secret': self.client_secret,
            'refresh_token': refresh_token
        }
        
        response = requests.post(self.token_url, data=data)
        
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Token refresh failed: {response.text}")
    
    def create_design(self, access_token, title, background_color='#FF6B6B', text_color='#FFFFFF'):
        """Create a new design with text overlay"""
        headers = {
            'Authorization': f'Bearer {access_token}',
            'Content-Type': 'application/json'
        }
        
        # Design creation payload
        design_data = {
            'type': 'PRESENTATION',  # Pinterest pin dimensions
            'title': f'Pin: {title[:50]}',
            'pages': [
                {
                    'elements': [
                        {
                            'type': 'RECTANGLE',
                            'x': 0,
                            'y': 0,
                            'width': 1000,
                            'height': 1500,
                            'fill': background_color
                        },
                        {
                            'type': 'TEXT',
                            'x': 50,
                            'y': 600,
                            'width': 900,
                            'height': 300,
                            'text': title,
                            'fontSize': 60,
                            'color': text_color,
                            'textAlign': 'CENTER',
                            'fontWeight': 'BOLD'
                        }
                    ]
                }
            ]
        }
        
        response = requests.post(
            f'{self.base_url}/designs',
            headers=headers,
            json=design_data
        )
        
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Design creation failed: {response.text}")
    
    def export_design(self, access_token, design_id, format='PNG'):
        """Export design as image"""
        headers = {
            'Authorization': f'Bearer {access_token}',
            'Content-Type': 'application/json'
        }
        
        export_data = {
            'format': format,
            'pages': [0]  # Export first page
        }
        
        response = requests.post(
            f'{self.base_url}/designs/{design_id}/exports',
            headers=headers,
            json=export_data
        )
        
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Design export failed: {response.text}")
    
    def get_export_status(self, access_token, export_id):
        """Check export status"""
        headers = {
            'Authorization': f'Bearer {access_token}'
        }
        
        response = requests.get(
            f'{self.base_url}/exports/{export_id}',
            headers=headers
        )
        
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Export status check failed: {response.text}")
    
    def download_export(self, access_token, export_id):
        """Download exported image"""
        headers = {
            'Authorization': f'Bearer {access_token}'
        }
        
        response = requests.get(
            f'{self.base_url}/exports/{export_id}/download',
            headers=headers
        )
        
        if response.status_code == 200:
            return response.content
        else:
            raise Exception(f"Download failed: {response.text}")

# Fallback image generation using PIL when Canva API is not available
def generate_fallback_pin(title, background_color='#FF6B6B', text_color='#FFFFFF'):
    """Generate pin using PIL as fallback"""
    from PIL import Image, ImageDraw, ImageFont
    
    # Pin dimensions (Pinterest standard)
    width, height = 1000, 1500
    
    # Create image with background color
    img = Image.new('RGB', (width, height), background_color)
    draw = ImageDraw.Draw(img)
    
    # Try to use a nice font, fallback to default if not available
    try:
        font = ImageFont.truetype("arial.ttf", 60)
    except:
        try:
            font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 60)
        except:
            font = ImageFont.load_default()
    
    # Word wrap function
    def wrap_text(text, font, max_width):
        lines = []
        words = text.split()
        current_line = []
        
        for word in words:
            current_line.append(word)
            test_line = ' '.join(current_line)
            bbox = draw.textbbox((0, 0), test_line, font=font)
            text_width = bbox[2] - bbox[0]
            
            if text_width > max_width:
                if len(current_line) > 1:
                    current_line.pop()
                    lines.append(' '.join(current_line))
                    current_line = [word]
                else:
                    lines.append(word)
                    current_line = []
        
        if current_line:
            lines.append(' '.join(current_line))
        
        return lines
    
    # Wrap the title
    wrapped_title = wrap_text(title, font, width - 100)
    
    # Calculate total text height
    line_height = 80
    total_text_height = len(wrapped_title) * line_height
    
    # Start position (centered)
    start_y = (height - total_text_height) // 2
    
    # Draw each line
    for i, line in enumerate(wrapped_title):
        bbox = draw.textbbox((0, 0), line, font=font)
        text_width = bbox[2] - bbox[0]
        x = (width - text_width) // 2
        y = start_y + (i * line_height)
        draw.text((x, y), line, fill=text_color, font=font)
    
    return img
