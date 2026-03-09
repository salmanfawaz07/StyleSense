# StyleSense Flask Backend - Setup & Running Guide

## 🎨 Project Overview

StyleSense is an AI-powered personal styling application that generates customized outfits based on your preferences, occasion, weather, and body measurements. It uses Google's Gemini AI for outfit generation.

## 📋 Requirements

- **Python 3.8+**
- **PostgreSQL** (for database)
- **Gemini API Key** (Already configured)

## 🚀 Quick Start

### 1. Install Dependencies

```bash
cd Backend
pip install -r requirements.txt
```

### 2. Setup PostgreSQL Database

Make sure PostgreSQL is running on your system.

**Option A: Using Default Settings (Recommended for Local Development)**
- Database: `stylesense`
- User: `postgres`
- Password: `postgres`
- Host: `localhost`
- Port: `5432`

Create the database:
```bash
createdb stylesense
```

Or using psql:
```bash
psql -U postgres -c "CREATE DATABASE stylesense;"
```

**Option B: Custom Database Configuration**
Edit the `.env` file and update the `DATABASE_URL`:
```
DATABASE_URL=dbname=your_db_name user=your_user password=your_password host=your_host port=5432
```

### 3. Environment Variables

The `.env` file is already configured with:
- ✅ Gemini API Key: `AIzaSyA8sS344t3c8w3kjglHQJEhQyWWL_-1d1w`
- ✅ Secret Key for Flask
- ✅ Database URL

### 4. Run the Application

```bash
python main.py
```

**Expected Output:**
```
🎨 Initializing StyleSense Backend...
✅ Database tables initialized successfully
🔑 Using Gemini API Key: AIzaSyA8sS344t3c8w3...
🚀 Starting Flask server on http://localhost:5000
📚 API Documentation available at http://localhost:5000/
```

### 5. Open in Browser

Navigate to: **http://localhost:5000**

## 🎯 Features

### Home Page (/)
- Generate outfits with AI
- Select occasion, weather, and mood
- View trending fashion styles
- Save generated outfits

### Dashboard (/dashboard)
- 📝 **Manage Profile**: Store body measurements for personalized recommendations
- 👗 **Wardrobe Management**: Add/remove clothing items
- 💾 **Saved Outfits**: View all your generated outfits

## 🔌 API Endpoints

### Profile Management
- `GET /api/profile/<user_id>` - Get user profile
- `POST /api/profile` - Create/update profile
- `PUT /api/profile/<user_id>` - Update profile details

### Outfit Generation
- `POST /api/generate/outfit` - Generate outfit using Gemini AI
  ```json
  {
    "occasion": "casual",
    "weather": "warm",
    "mood": "confident",
    "user_profile": { "skin_tone": "Medium" }
  }
  ```

### Wardrobe
- `GET /api/wardrobe/<user_id>` - Get wardrobe items
- `POST /api/wardrobe/<user_id>` - Add wardrobe item
- `DELETE /api/wardrobe/<user_id>/<item_id>` - Delete wardrobe item

### Saved Outfits
- `GET /api/outfits/<user_id>` - Get saved outfits
- `POST /api/outfits/<user_id>` - Save generated outfit

### Trends
- `GET /api/trends` - Get current fashion trends

### Health Check
- `GET /api/health` - API health status

## 📁 Project Structure

```
Backend/
├── main.py                 # Flask application
├── requirements.txt        # Python dependencies
├── .env                    # Configuration (Gemini API key, DB URL)
├── templates/              # HTML templates
│   ├── base.html          # Base template with styling
│   ├── index.html         # Home page (outfit generator)
│   └── dashboard.html     # User dashboard
└── README.md              # This file
```

## 🛠️ Troubleshooting

### Database Connection Error
```
Error: could not connect to server: Connection refused
```
**Solution**: Make sure PostgreSQL is running
```bash
# On Windows
net start PostgreSQL14

# On macOS (using Homebrew)
brew services start postgresql

# On Linux
sudo systemctl start postgresql
```

### Gemini API Error
If outfit generation fails, it will use demo data automatically. Verify your API key is correct in `.env`

### Port Already in Use
If port 5000 is in use, change it in `main.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change port here
```

### Template Not Found
Ensure the `templates/` folder exists and contains HTML files

## 📊 Database Schema

**users** table
- id (Primary Key)
- name
- email
- created_at

**profiles** table
- id (Primary Key)
- user_id (Foreign Key)
- height, weight, chest, waist, shoulders, hips
- skin_tone, leg_length
- created_at

**wardrobe_items** table
- id (Primary Key)
- user_id (Foreign Key)
- name, category, color, clothing_type
- image_url
- created_at

**outfits** table
- id (Primary Key)
- user_id (Foreign Key)
- outfit_data (JSONB)
- created_at

## 🔐 Security Notes

⚠️ **Important for Production:**
1. Change `SECRET_KEY` in `.env` to a strong random value
2. Update `CORS` allowed origins (currently only localhost:3000)
3. Use environment-specific database URLs
4. Never commit `.env` file to version control
5. Implement proper authentication instead of demo user

## 📝 Example Usage

### Generate an Outfit
```python
curl -X POST http://localhost:5000/api/generate/outfit \
  -H "Content-Type: application/json" \
  -d '{
    "occasion": "date",
    "weather": "warm",
    "mood": "elegant",
    "user_profile": {"skin_tone": "Medium"}
  }'
```

## 🎨 Tech Stack

- **Backend**: Flask 3.0.0
- **Database**: PostgreSQL with psycopg2
- **AI**: Google Gemini API
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **CORS**: Flask-CORS for cross-origin requests

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Verify `.env` configuration
3. Ensure PostgreSQL is running
4. Check Flask debug output in terminal

## 🎉 Ready to Use!

Your StyleSense backend is now ready for style recommendations! 

🎨 **Happy Styling!** ✨
