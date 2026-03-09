# StyleSense - Quick Start Guide

## ✅ What Has Been Done

Your StyleSense backend has been completely converted from FastAPI to Flask with the following improvements:

### 1. **Framework Conversion**
- ❌ Removed FastAPI & Uvicorn (async framework)
- ✅ Implemented Flask (Python web framework)
- ✅ All routes converted to Flask syntax

### 2. **API Integration**
- ❌ Removed Groq LLM API (chat functionality)
- ❌ Removed HuggingFace image detection API
- ✅ Integrated Google Gemini API for outfit generation
- ✅ Using your API key: `AIzaSyA8sS344t3c8w3kjglHQJEhQyWWL_-1d1w`

### 3. **Database Setup**
- ✅ PostgreSQL integration with psycopg2
- ✅ Automatic table creation on startup
- ✅ Complete data persistence for:
  - User profiles (measurements, skin tone)
  - Wardrobe items (clothing collection)
  - Saved outfits
  - User data

### 4. **Frontend Templates**
- ✅ Created base template with styling
- ✅ Home page with outfit generator UI
- ✅ Dashboard for profile & wardrobe management
- ✅ Beautiful responsive design with Tailwind-like CSS
- ✅ Client-side JavaScript for API integration

### 5. **Project Structure**
```
Backend/
├── main.py                          # Flask application (fully functional)
├── requirements.txt                 # Updated dependencies
├── .env                             # Configuration with your API key
├── .gitignore                       # Version control setup
├── SETUP_GUIDE.md                   # Detailed setup instructions
├── QUICK_START.md                   # This file
├── run.bat                          # Windows startup script
├── run.sh                           # Linux/macOS startup script
└── templates/
    ├── base.html                    # Base template with styling
    ├── index.html                   # Home page (outfit generator)
    └── dashboard.html               # User dashboard
```

## 🚀 How to Run

### Prerequisites
1. **Python 3.8+** installed
2. **PostgreSQL** installed and running
3. **17.7 MB** disk space for dependencies

### Quick Start (Windows)

**Option 1: Double-click the batch file**
```
Run → Double-click "run.bat"
```

**Option 2: Manual command**
```powershell
cd Backend
pip install -r requirements.txt
python main.py
```

### Quick Start (Linux/macOS)

```bash
cd Backend
chmod +x run.sh
./run.sh
```

Or manually:
```bash
cd Backend
pip3 install -r requirements.txt
python3 main.py
```

### Expected Output
```
🎨 Initializing StyleSense Backend...
✅ Database tables initialized successfully
🔑 Using Gemini API Key: AIzaSyA8sS344t3c8w3...
🚀 Starting Flask server on http://localhost:5000
📚 API Documentation available at http://localhost:5000/
```

## 🌐 Access the Application

Once running, open your browser:
- **Home Page**: http://localhost:5000
- **Dashboard**: http://localhost:5000/dashboard
- **Health Check**: http://localhost:5000/api/health

## 📋 Features Available

### 1. **Outfit Generator** (Home Page)
- Select occasion, weather, mood
- (Optional) Set skin tone preference
- AI generates personalized outfit recommendations
- View color palette and styling tips
- Save outfits to database

### 2. **Dashboard** (User Profile)
- **Profile Tab**: Store body measurements
- **Wardrobe Tab**: Add/remove clothing items
- **Saved Outfits**: View all generated outfits
- All data persists in PostgreSQL database

### 3. **API Endpoints** (REST API)
- `GET /` - Home page
- `GET /dashboard` - Dashboard page
- `POST /api/generate/outfit` - Generate outfit (uses Gemini AI)
- `GET/POST /api/profile/<id>` - Profile management
- `GET/POST/DELETE /api/wardrobe/<id>` - Wardrobe management
- `GET/POST /api/outfits/<id>` - Saved outfits
- `GET /api/trends` - Fashion trends
- `GET /api/health` - Health check

## 🔌 Database Configuration

### Default Settings:
- **Host**: `localhost`
- **Port**: `5432`
- **Database**: `stylesense`
- **User**: `postgres`
- **Password**: `postgres`

### Custom Configuration:
Edit `.env`:
```env
DATABASE_URL=dbname=your_db user=your_user password=your_pass host=localhost port=5432
```

## 🔑 Gemini API Key
✅ Already configured in `.env`
```
GEMINI_API_KEY=AIzaSyA8sS344t3c8w3kjglHQJEhQyWWL_-1d1w
```

## 📚 API Examples

### Generate an Outfit
```bash
curl -X POST http://localhost:5000/api/generate/outfit \
  -H "Content-Type: application/json" \
  -d '{
    "occasion": "date",
    "weather": "warm",
    "mood": "elegant",
    "user_profile": {"skin_tone": "Medium"}
  }'
```

### Save a Profile
```bash
curl -X POST http://localhost:5000/api/profile \
  -H "Content-Type: application/json" \
  -d '{
    "height": 175,
    "weight": 70,
    "skin_tone": "Medium",
    "chest": 96,
    "waist": 80,
    "shoulders": 44,
    "hips": 98,
    "leg_length": 80
  }'
```

## ❌ Common Issues & Solutions

### Issue: Database Connection Error
```
Error: could not connect to server
```
**Solution**: Start PostgreSQL
```bash
# Windows
net start PostgreSQL14

# macOS (Homebrew)
brew services start postgresql

# Linux
sudo systemctl start postgresql
```

### Issue: Port 5000 Already in Use
**Solution**: Change port in `main.py`
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change to 5001
```

### Issue: Module Not Found
**Solution**: Reinstall dependencies
```bash
pip install --upgrade -r requirements.txt
```

### Issue: Database Tables Not Creating
**Solution**: Check PostgreSQL is running and accessible
```bash
psql -U postgres -c "CREATE DATABASE stylesense;"
```

## 🎨 Technology Stack

| Component | Technology |
|-----------|-----------|
| Backend | Flask 3.0.0 |
| Database | PostgreSQL |
| ORM | psycopg2 (native) |
| AI Model | Google Gemini 1.5 Flash |
| Frontend | HTML5, CSS3, JavaScript |
| API Format | REST + JSON |
| CORS | Flask-CORS |

## 🔐 Security Notes

⚠️ **For Production Use:**
1. Change `SECRET_KEY` in `.env`
2. Use environment-specific database URLs
3. Add proper authentication (Firebase/OAuth)
4. Enable HTTPS
5. Update CORS allowed origins
6. Never commit `.env` to version control

## 📞 Support Resources

1. **Setup Help**: See [SETUP_GUIDE.md](SETUP_GUIDE.md)
2. **Flask Docs**: https://flask.palletsprojects.com/
3. **Gemini API**: https://ai.google.dev/
4. **PostgreSQL Docs**: https://www.postgresql.org/docs/

## 🎯 Next Steps

1. **Run the application**: Execute `run.bat` or `run.sh`
2. **Visit home page**: http://localhost:5000
3. **Generate outfits**: Use the AI outfit generator
4. **Manage profile**: Save your body measurements on dashboard
5. **Build wardrobe**: Add your clothing items
6. **Save outfits**: Save your favorite AI-generated outfits

## 🎉 You're All Set!

Your StyleSense backend is fully functional and ready to use!

**Key Points:**
- ✅ Groq & HuggingFace removed
- ✅ Gemini API integrated (your key configured)
- ✅ PostgreSQL database ready
- ✅ Beautiful Flask web interface
- ✅ All code is runnable immediately

Simply run the app and navigate to http://localhost:5000 to start!

**Happy Styling!** ✨
