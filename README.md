# WordShift

A web application for processing Microsoft Word documents with custom font transformations. WordShift allows you to migrate content from one document to another while preserving headers, footers, and formatting, with the ability to apply custom fonts throughout.

## 🚀 Features

- **Document Content Migration** - Transfer content from source to target documents
- **Header/Footer Preservation** - Maintains headers and footers from target document
- **Font Customization** - Apply custom fonts and sizes to entire documents
- **Formatting Preservation** - Keeps bold, italic, underline, and other formatting
- **Table Support** - Handles tables with proper formatting transfer
- **Numbering Support** - Updates fonts in numbered lists
- **Web Interface** - Modern, responsive React frontend
- **Docker Support** - Easy deployment with Docker containers

## 🛠️ Tech Stack

### Backend
- **Python 3.x** with Flask
- **python-docx** for Word document processing
- **Flask-CORS** for cross-origin requests
- **Gunicorn** for production server

### Frontend
- **React 19** with Vite
- **TailwindCSS** for styling
- **Axios** for API requests
- **Lucide React** for icons
- **Next Themes** for dark mode support

## 📋 Prerequisites

### For Local Development
- Python 3.8+
- Node.js 18+
- npm or yarn

### For Docker Deployment
- Docker
- Docker Compose

## 🏃 Quick Start

### Option 1: Docker (Recommended)

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd wordshift
   ```

2. **Build and run with Docker Compose**
   ```bash
   docker-compose up -d
   ```

3. **Access the application**
   - Open your browser to `http://localhost`
   - The backend API runs internally on the Docker network

4. **Stop the application**
   ```bash
   docker-compose down
   ```

### Option 2: Local Development

#### Backend Setup

1. **Navigate to project root**
   ```bash
   cd wordshift
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r backend/requirements.txt
   ```

4. **Run the backend**
   ```bash
   python main.py
   ```
   The backend will run on `http://localhost:5000`

#### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Run development server**
   ```bash
   npm run dev
   ```
   The frontend will run on `http://localhost:5173`

## 📁 Project Structure

```
wordshift/
├── backend/
│   ├── Dockerfile           # Backend container configuration
│   ├── .dockerignore       # Docker ignore rules
│   ├── app.py              # Flask API application
│   └── requirements.txt    # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── App.jsx         # Main application component
│   │   └── index.css       # Global styles
│   ├── Dockerfile          # Frontend container configuration
│   ├── .dockerignore       # Docker ignore rules
│   ├── package.json        # Node dependencies
│   └── vite.config.js      # Vite configuration
├── main.py                 # Standalone document processor
├── docker-compose.yml      # Docker orchestration
├── .gitignore             # Git ignore rules
├── DEPLOYMENT.md          # Deployment instructions
└── README.md              # This file
```

## 🔧 Configuration

### Environment Variables

The application uses the following environment variables:

- `FLASK_ENV` - Set to `production` for production deployment (default in Docker)
- Backend runs on port `5000` internally
- Frontend nginx serves on port `80`

### Docker Ports

- **Frontend**: Port `80` (mapped to host)
- **Backend**: Internal network only (accessed via Docker network)

## 📝 Usage

### Web Interface

1. Open the application in your browser
2. Upload your source document (content to migrate)
3. Upload your target document (headers/footers to preserve)
4. Specify the output filename
5. Choose font name and size
6. Click "Process Documents"
7. Download the processed document

### Standalone Script

You can also use the standalone `main.py` script:

```bash
python main.py
```

Follow the prompts to:
- Specify output document name
- Choose font name (default: Times New Roman)
- Choose font size (default: 12)

**Note**: Place `source.docx` and `Target.docx` in the project root before running.

## 🐳 Docker Details

### Building Images

Build individual services:
```bash
# Backend
docker build -f backend/Dockerfile -t wordshift-backend .

# Frontend
docker build -f frontend/Dockerfile -t wordshift-frontend ./frontend
```

### Docker Compose Commands

```bash
# Start services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Rebuild and restart
docker-compose up -d --build
```

## 🚢 Deployment

For detailed deployment instructions, see [DEPLOYMENT.md](DEPLOYMENT.md).

### Quick Deploy to Server

1. **Clone repository on server**
   ```bash
   git clone <your-repo-url>
   cd wordshift
   ```

2. **Run with Docker Compose**
   ```bash
   docker-compose up -d
   ```

3. **Access via server IP**
   ```
   http://<server-ip>
   ```

## 🧪 Development

### Frontend Development

```bash
cd frontend
npm run dev      # Start dev server
npm run build    # Build for production
npm run preview  # Preview production build
npm run lint     # Run ESLint
```

### Backend Development

The backend uses Flask with auto-reload in development mode. Simply edit files and the server will restart automatically.

## 📦 Dependencies

### Backend Dependencies
- `flask` - Web framework
- `flask-cors` - CORS support
- `python-docx` - Word document processing
- `gunicorn` - Production WSGI server

### Frontend Dependencies
- `react` & `react-dom` - UI framework
- `vite` - Build tool
- `axios` - HTTP client
- `tailwindcss` - CSS framework
- `lucide-react` - Icon library
- `next-themes` - Theme management

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License.

## 🐛 Troubleshooting

### Docker Issues

**Port 80 already in use:**
```bash
# Change the port mapping in docker-compose.yml
ports:
  - "8080:80"  # Use port 8080 instead
```

**Permission denied:**
```bash
sudo docker-compose up -d
```

### Local Development Issues

**Backend not starting:**
- Ensure virtual environment is activated
- Check all dependencies are installed: `pip install -r backend/requirements.txt`

**Frontend not building:**
- Clear node_modules: `rm -rf node_modules && npm install`
- Clear Vite cache: `rm -rf node_modules/.vite`

**CORS errors:**
- Ensure backend is running on port 5000
- Check Flask-CORS is properly configured

## 📞 Support

For issues and questions:
- Open an issue on GitHub
- Check existing issues for solutions

## 🎯 Roadmap

- [ ] Add support for more document formats
- [ ] Batch processing capabilities
- [ ] Advanced formatting options
- [ ] Document preview before download
- [ ] User authentication
- [ ] Cloud storage integration

---

**Made with ❤️ for document processing automation**
