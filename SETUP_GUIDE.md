# Pinterest Pin Generator - Setup Guide 🚀

## Quick Start

### Option 1: Automated Setup (Windows)
```bash
# Double-click start.bat or run in PowerShell
./start.bat
```

### Option 2: Manual Setup

#### 1. Backend Setup
```bash
# Install Python dependencies
pip install -r requirements.txt

# Start Flask server
cd backend
python app.py
```

#### 2. Frontend Setup
```bash
# Install Node.js dependencies
cd frontend
npm install

# Start React server
npm start
```

## Canva API Integration (Optional but Recommended)

### Step 1: Create Canva Developer Account
1. Go to [Canva Developers](https://www.canva.com/developers/)
2. Sign up for a developer account
3. Enable Multi-Factor Authentication (MFA)

### Step 2: Create Integration
1. Click "Create Integration"
2. Fill in the required details:
   - **Name**: Pinterest Pin Generator
   - **Description**: Automated pin generation for affiliate marketing
   - **Redirect URI**: `http://localhost:5000/auth/canva/callback`
3. Note down your **Client ID** and **Client Secret**

### Step 3: Configure Environment Variables
1. Copy `env.example` to `.env` in the backend folder
2. Add your Canva credentials:
```env
CANVA_CLIENT_ID=your_client_id_here
CANVA_CLIENT_SECRET=your_client_secret_here
CANVA_REDIRECT_URI=http://localhost:5000/auth/canva/callback
FLASK_SECRET_KEY=your_secret_key_here
```

### Step 4: Restart Backend
After adding credentials, restart the Flask server:
```bash
cd backend
python app.py
```

## Testing the Application

### 1. Access the Application
- Open your browser to `http://localhost:3000`
- You should see the Pinterest Pin Generator interface

### 2. Test with Sample Data
- Use the provided `sample_data.xlsx` file
- Upload it through the web interface
- Verify that pins are generated and downloadable

### 3. Test Canva Integration (if configured)
- Click "Connect to Canva" in the web interface
- Complete the OAuth flow
- Upload Excel data and verify Canva-generated pins

## Excel File Format

Your Excel file must contain these exact columns:

| Column | Description | Example |
|--------|-------------|---------|
| `title` | Text displayed on the pin | "10 Amazing Health Benefits of Green Tea" |
| `keywords` | SEO keywords and file naming | "green tea health benefits wellness" |
| `metadata` | Additional pin metadata | "Healthy lifestyle tips for better living" |
| `link` | Destination URL | "https://example.com/green-tea-benefits" |

### Sample Excel Structure:
```
title | keywords | metadata | link
10 Amazing Health Benefits of Green Tea | green tea health benefits wellness | Healthy lifestyle tips for better living | https://example.com/green-tea-benefits
5 Easy Yoga Poses for Beginners | yoga beginner poses fitness | Simple yoga exercises for daily wellness | https://example.com/beginner-yoga
```

## Troubleshooting

### Common Issues

#### 1. Backend Won't Start
```bash
# Check Python version (requires 3.8+)
python --version

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

#### 2. Frontend Won't Start
```bash
# Clear npm cache
npm cache clean --force

# Delete node_modules and reinstall
rm -rf node_modules
npm install
```

#### 3. Canva API Not Working
- Verify credentials in `.env` file
- Check redirect URI matches exactly: `http://localhost:5000/auth/canva/callback`
- Ensure MFA is enabled on Canva account
- Check browser console for error messages

#### 4. File Upload Errors
- Ensure Excel file has required columns
- Check file size (max 16MB)
- Verify file format (.xlsx, .xls, .csv)

#### 5. Image Generation Fails
- Check backend logs for error messages
- Verify PIL/Pillow installation
- Ensure write permissions in `generated_pins` folder

### Debug Mode
To enable debug logging:
```bash
# Set environment variable
export FLASK_DEBUG=1

# Or modify backend/app.py
app.run(debug=True, host='0.0.0.0', port=5000)
```

## File Structure
```
mummaBot/
├── backend/
│   ├── app.py              # Main Flask application
│   ├── canva_api.py        # Canva API integration
│   ├── uploads/            # Temporary file uploads
│   └── generated_pins/     # Generated pin images
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/     # React components
│   │   │   ├── FileUpload.js
│   │   │   ├── PinGallery.js
│   │   │   ├── Header.js
│   │   │   └── CanvaIntegration.js
│   │   ├── App.js         # Main app component
│   │   └── App.css        # Styling
│   └── package.json       # Frontend dependencies
├── requirements.txt        # Backend dependencies
├── sample_data.xlsx       # Sample Excel file
├── start.bat             # Windows startup script
├── start.sh              # Unix startup script
└── README.md             # Project documentation
```

## API Endpoints

### Backend API (`http://localhost:5000`)

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/upload` | POST | Upload and process Excel file |
| `/api/download/<filename>` | GET | Download generated pin |
| `/api/pins` | GET | Get list of generated pins |
| `/api/canva/auth` | GET | Initiate Canva OAuth |
| `/api/canva/status` | GET | Check Canva connection |
| `/api/canva/disconnect` | POST | Disconnect Canva |
| `/api/health` | GET | Health check |

## Next Steps

### Phase 2 Development
Once Phase 1 is working perfectly:
1. Implement AI-generated images related to content
2. Add Pinterest API integration for direct posting
3. Create template system for different pin styles
4. Add batch download functionality
5. Implement analytics and performance tracking

### Production Deployment
For production use:
1. Use a production WSGI server (Gunicorn)
2. Set up proper environment variables
3. Configure HTTPS/SSL certificates
4. Set up database for user management
5. Implement proper error logging and monitoring

## Support

If you encounter any issues:
1. Check the troubleshooting section above
2. Review the backend logs for error messages
3. Verify all dependencies are installed correctly
4. Ensure file permissions are set properly

---

**Happy Pin Generating! 🎉**
