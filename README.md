# Pinterest Pin Generator 🎨

An automated Pinterest pin generation system designed to streamline affiliate marketing workflows. This tool helps create beautiful Pinterest pins from Excel data with customizable styling and automated processing.

## Features ✨

- **Excel/CSV Upload**: Upload your content data in Excel or CSV format
- **Automated Pin Generation**: Generate Pinterest-ready pins with text overlays
- **Custom Styling**: Plain colored backgrounds with customizable text colors
- **Batch Processing**: Process multiple pins from a single Excel file
- **Download Ready**: Download generated pins for immediate use
- **Modern UI**: Beautiful, responsive interface for easy use

## Phase 1 Implementation 🚀

This current version focuses on Phase 1 functionality:
- Plain colored backgrounds with text overlays
- Excel data processing
- Pin generation and download
- Ready for Canva API integration

## Project Structure 📁

```
mummaBot/
├── backend/
│   ├── app.py              # Flask backend server
│   ├── uploads/            # Temporary file uploads
│   └── generated_pins/     # Generated pin images
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── App.js         # Main app component
│   │   └── App.css        # Styling
│   └── package.json       # Frontend dependencies
├── requirements.txt        # Backend dependencies
├── sample_data.xlsx       # Sample Excel file for testing
└── README.md             # This file
```

## Setup Instructions 🛠️

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Flask server:**
   ```bash
   cd backend
   python app.py
   ```
   The backend will run on `http://localhost:5000`

### Frontend Setup

1. **Install Node.js dependencies:**
   ```bash
   cd frontend
   npm install
   ```

2. **Start the React development server:**
   ```bash
   npm start
   ```
   The frontend will run on `http://localhost:3000`

## Excel File Format 📊

Your Excel file must contain these columns:

| Column | Description | Example |
|--------|-------------|---------|
| `title` | Text to display on the pin | "10 Amazing Health Benefits of Green Tea" |
| `keywords` | Keywords for SEO and file naming | "green tea health benefits wellness" |
| `metadata` | Additional metadata for the pin | "Healthy lifestyle tips for better living" |
| `link` | Destination URL for the pin | "https://example.com/green-tea-benefits" |

### Sample Excel File
Use `sample_data.xlsx` as a template for your own data.

## Usage Guide 📖

1. **Start both servers** (backend and frontend)
2. **Open your browser** to `http://localhost:3000`
3. **Upload your Excel file** using the drag-and-drop interface
4. **Wait for processing** - the system will generate pins for each row
5. **Download your pins** - click the download button on each generated pin
6. **Use on Pinterest** - upload the pins to Pinterest with the provided links

## API Endpoints 🔌

### Backend API (`http://localhost:5000`)

- `POST /api/upload` - Upload and process Excel file
- `GET /api/download/<filename>` - Download generated pin
- `GET /api/pins` - Get list of generated pins
- `GET /api/health` - Health check endpoint

## Customization 🎨

### Pin Styling
Currently, pins are generated with:
- **Size**: 1000x1500 pixels (Pinterest standard)
- **Background**: Customizable colors (default: #FF6B6B)
- **Text**: White text with automatic word wrapping
- **Font**: Arial or system default

### Color Customization
You can modify colors in `backend/app.py`:
```python
def generate_pin_with_text(title, keywords, metadata, link, 
                          background_color='#FF6B6B', text_color='#FFFFFF'):
```

## Future Enhancements (Phase 2) 🔮

- **Canva API Integration**: Generate images related to content
- **Pinterest API Integration**: Direct pin posting to Pinterest
- **Advanced Styling**: More design options and templates
- **Batch Download**: Download all pins as a ZIP file
- **Template System**: Pre-designed pin templates
- **Analytics**: Track pin performance and engagement

## Troubleshooting 🔧

### Common Issues

1. **File Upload Fails**
   - Ensure your Excel file has the required columns
   - Check file format (.xlsx, .xls, .csv only)
   - Verify file size (should be under 10MB)

2. **Backend Connection Error**
   - Make sure Flask server is running on port 5000
   - Check for port conflicts
   - Verify all dependencies are installed

3. **Frontend Not Loading**
   - Ensure React server is running on port 3000
   - Check Node.js version compatibility
   - Clear browser cache if needed

## Contributing 🤝

This is a personal project for affiliate marketing automation. Feel free to fork and modify for your own needs!

## License 📄

This project is for personal use. Please respect any third-party API terms of service when integrating external services.

---

**Happy Pin Generating! 🎉**

For questions or support, please check the troubleshooting section or review the code documentation.
