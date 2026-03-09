"""
StyleSense Flask Backend
Run: python main.py
"""

from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
import os, json, requests, sqlite3
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__, template_folder='templates', static_folder='static')
app.secret_key = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
CORS(app)

# ─── ENV VARIABLES ───────────────────────────────────────────
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "AIzaSyA8sS344t3c8w3kjglHQJEhQyWWL_-1d1w")
DATABASE_PATH = os.path.join(os.path.dirname(__file__), 'stylesense.db')

# ─── DATABASE HELPER ──────────────────────────────────────────
def get_db_connection():
    """Create SQLite database connection"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        conn.row_factory = sqlite3.Row
        return conn
    except Exception as e:
        print(f"Database connection error: {e}")
        return None

def init_db():
    """Initialize database tables"""
    conn = get_db_connection()
    if not conn:
        print("Could not initialize database")
        return
    
    try:
        cur = conn.cursor()
        # Users table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # User profiles table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS profiles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER REFERENCES users(id),
                height REAL,
                weight REAL,
                skin_tone TEXT,
                chest REAL,
                waist REAL,
                shoulders REAL,
                hips REAL,
                leg_length REAL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Wardrobe items table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS wardrobe_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER REFERENCES users(id),
                name TEXT,
                category TEXT,
                color TEXT,
                clothing_type TEXT,
                image_url TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Saved outfits table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS outfits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER REFERENCES users(id),
                outfit_data TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        conn.commit()
        print("✅ Database tables initialized successfully")
    except Exception as e:
        print(f"Database initialization error: {e}")
    finally:
        conn.close()

# ─── AUTH HELPER ─────────────────────────────────────────────
def get_user_id():
    """Get current user ID from session"""
    return session.get('user_id', 1)  # Default to user 1 for demo

# ─── ROUTES: HOME ─────────────────────────────────────────────
@app.route('/')
def home():
    """Home page"""
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    """Dashboard page"""
    user_id = get_user_id()
    conn = get_db_connection()
    
    profile_data = {}
    wardrobe_items = []
    
    if conn:
        try:
            cur = conn.cursor()
            # Get user profile
            cur.execute("SELECT * FROM profiles WHERE user_id = ? LIMIT 1", (user_id,))
            profile = cur.fetchone()
            if profile:
                profile_data = dict(profile)
            
            # Get wardrobe items
            cur.execute("SELECT * FROM wardrobe_items WHERE user_id = ?", (user_id,))
            wardrobe_items = [dict(row) for row in cur.fetchall()]
            conn.close()
        except Exception as e:
            print(f"Error: {e}")
    
    return render_template('dashboard.html', profile=profile_data, wardrobe=wardrobe_items)

# ─── API ROUTES: PROFILE ──────────────────────────────────────
@app.route('/api/profile/<int:user_id>', methods=['GET'])
def get_profile(user_id):
    """Get user profile"""
    conn = get_db_connection()
    profile_data = {}
    
    if conn:
        try:
            cur = conn.cursor()
            cur.execute("SELECT * FROM profiles WHERE user_id = ? LIMIT 1", (user_id,))
            profile = cur.fetchone()
            if profile:
                profile_data = dict(profile)
            conn.close()
        except Exception as e:
            print(f"Error: {e}")
    
    return jsonify(profile_data if profile_data else {
        "user_id": user_id,
        "height": 175,
        "weight": 70,
        "skin_tone": "Medium",
        "chest": 96,
        "waist": 80,
        "shoulders": 44,
        "hips": 98,
        "leg_length": 80,
    })

@app.route('/api/profile', methods=['POST'])
def create_profile():
    """Save user profile to database"""
    user_id = get_user_id()
    data = request.json
    
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500
    
    try:
        cur = conn.cursor()
        # Check if profile exists
        cur.execute("SELECT id FROM profiles WHERE user_id = ?", (user_id,))
        exists = cur.fetchone()
        
        if exists:
            # Update existing
            cur.execute("""
                UPDATE profiles 
                SET height=?, weight=?, skin_tone=?, chest=?, waist=?, shoulders=?, hips=?, leg_length=?
                WHERE user_id = ?
            """, (
                data.get('height'),
                data.get('weight'),
                data.get('skin_tone'),
                data.get('chest'),
                data.get('waist'),
                data.get('shoulders'),
                data.get('hips'),
                data.get('leg_length'),
                user_id
            ))
        else:
            # Insert new
            cur.execute("""
                INSERT INTO profiles (user_id, height, weight, skin_tone, chest, waist, shoulders, hips, leg_length)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                user_id,
                data.get('height'),
                data.get('weight'),
                data.get('skin_tone'),
                data.get('chest'),
                data.get('waist'),
                data.get('shoulders'),
                data.get('hips'),
                data.get('leg_length')
            ))
        conn.commit()
        conn.close()
        return jsonify({"status": "saved", "message": "Profile created successfully"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/profile/<int:user_id>', methods=['PUT'])
def update_profile(user_id):
    """Update user profile"""
    data = request.json
    
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500
    
    try:
        cur = conn.cursor()
        cur.execute("""
            UPDATE profiles 
            SET height=?, weight=?, skin_tone=?, chest=?, waist=?, shoulders=?, hips=?, leg_length=?
            WHERE user_id = ?
        """, (
            data.get('height'),
            data.get('weight'),
            data.get('skin_tone'),
            data.get('chest'),
            data.get('waist'),
            data.get('shoulders'),
            data.get('hips'),
            data.get('leg_length'),
            user_id
        ))
        conn.commit()
        conn.close()
        return jsonify({"status": "updated", "profile": data})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ─── ROUTES: AI OUTFIT GENERATION ─────────────────────────────
@app.route('/api/generate/outfit', methods=['POST'])
def generate_outfit():
    """Generate outfit using Gemini AI"""
    user_id = get_user_id()
    data = request.json
    
    occasion = data.get('occasion', 'casual')
    weather = data.get('weather', 'mild')
    mood = data.get('mood', 'confident')
    
    # Build context from user profile
    conn = get_db_connection()
    profile_context = ""
    
    if conn:
        try:
            cur = conn.cursor()
            cur.execute("SELECT * FROM profiles WHERE user_id = ? LIMIT 1", (user_id,))
            profile = cur.fetchone()
            if profile:
                profile_dict = dict(profile)
                profile_context = f"""
- Height: {profile_dict.get('height')}cm
- Weight: {profile_dict.get('weight')}kg
- Skin tone: {profile_dict.get('skin_tone')}
- Chest: {profile_dict.get('chest')}cm
- Waist: {profile_dict.get('waist')}cm
"""
            conn.close()
        except Exception as e:
            print(f"Error: {e}")
    
    prompt = f"""You are a world-class personal stylist AI. Generate a complete outfit recommendation.

Context:
- Occasion: {occasion}
- Weather: {weather}  
- Mood/Vibe: {mood}
{profile_context}

Return ONLY a JSON object with this exact structure:
{{
  "top": "detailed top item description",
  "bottom": "detailed bottom item description", 
  "shoes": "detailed shoes description",
  "accessories": "detailed accessories description",
  "vibe": "2-3 word style vibe name",
  "styling_tip": "one actionable styling tip",
  "color_palette": ["color1", "color2", "color3"]
}}"""

    try:
        response = requests.post(
            f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={GEMINI_API_KEY}",
            json={"contents": [{"parts": [{"text": prompt}]}]},
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            text = data["candidates"][0]["content"]["parts"][0]["text"]
            # Strip markdown fences if present
            text = text.strip().strip("```json").strip("```").strip()
            outfit = json.loads(text)
            outfit["source"] = "gemini"
            return jsonify(outfit)
        else:
            return fallback_outfit()
    except Exception as e:
        print(f"Gemini API error: {e}")
        return fallback_outfit()

def fallback_outfit():
    """Demo fallback outfit"""
    return jsonify({
        "top": "Crisp white linen Oxford shirt (slightly oversized)",
        "bottom": "Slim-fit navy chinos, rolled once at the ankle",
        "shoes": "Tan leather loafers — no socks for that effortless look",
        "accessories": "Brown leather watch + slim silver bracelet",
        "vibe": "Smart Casual",
        "styling_tip": "Tuck the shirt halfway in the front for intentional asymmetry.",
        "color_palette": ["#F5F5F0", "#1B2A4A", "#C4A882"],
        "source": "demo"
    })

# ─── ROUTES: WARDROBE ──────────────────────────────────────────
@app.route('/api/wardrobe/<int:user_id>', methods=['GET'])
def get_wardrobe(user_id):
    """Get user's wardrobe from database"""
    conn = get_db_connection()
    items = []
    
    if conn:
        try:
            cur = conn.cursor()
            cur.execute("SELECT * FROM wardrobe_items WHERE user_id = ?", (user_id,))
            items = [dict(row) for row in cur.fetchall()]
            conn.close()
        except Exception as e:
            print(f"Error: {e}")
    
    if not items:
        # Demo data
        items = [
            {"id": 1, "name": "White Oversized Tee", "clothing_type": "T-Shirt", "color": "White", "category": "Tops"},
            {"id": 2, "name": "Navy Slim Chinos", "clothing_type": "Pants", "color": "Navy", "category": "Bottoms"},
            {"id": 3, "name": "Black Leather Jacket", "clothing_type": "Jacket", "color": "Black", "category": "Outerwear"},
        ]
    
    return jsonify({"items": items, "total": len(items)})

@app.route('/api/wardrobe/<int:user_id>', methods=['POST'])
def add_wardrobe_item(user_id):
    """Add wardrobe item"""
    data = request.json
    
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500
    
    try:
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO wardrobe_items (user_id, name, category, color, clothing_type, image_url)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            user_id,
            data.get('name'),
            data.get('category'),
            data.get('color'),
            data.get('clothing_type'),
            data.get('image_url')
        ))
        conn.commit()
        conn.close()
        return jsonify({"status": "added", "item_id": f"item_{int(datetime.now().timestamp())}"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/wardrobe/<int:user_id>/<int:item_id>', methods=['DELETE'])
def delete_wardrobe_item(user_id, item_id):
    """Delete wardrobe item"""
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500
    
    try:
        cur = conn.cursor()
        cur.execute("DELETE FROM wardrobe_items WHERE id = ? AND user_id = ?", (item_id, user_id))
        conn.commit()
        conn.close()
        return jsonify({"status": "deleted", "item_id": item_id})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ─── ROUTES: TRENDS ────────────────────────────────────────────
@app.route('/api/trends', methods=['GET'])
def get_trends():
    """Get fashion trends"""
    return jsonify({"trends": [
        {"id": 1, "title": "Quiet Luxury", "description": "Understated elegance through neutral tones and fine fabrics.", "tags": ["Minimalist", "Premium", "SS2025"]},
        {"id": 2, "title": "Dopamine Dressing", "description": "Bold saturated colors to boost energy and confidence.", "tags": ["Colorful", "Bold", "Trending"]},
        {"id": 3, "title": "Neo-Gorpcore", "description": "Technical outdoor wear elevated to streetwear.", "tags": ["Functional", "Street", "AW2025"]},
    ]})

@app.route('/api/trends', methods=['POST'])
def add_trend():
    """Add new fashion trend"""
    data = request.json
    return jsonify({"status": "added", "trend_id": f"trend_{int(datetime.now().timestamp())}"})

# ─── ROUTES: OUTFITS ───────────────────────────────────────────
@app.route('/api/outfits/<int:user_id>', methods=['GET'])
def get_saved_outfits(user_id):
    """Get user's saved outfits"""
    conn = get_db_connection()
    outfits = []
    
    if conn:
        try:
            cur = conn.cursor()
            cur.execute("SELECT * FROM outfits WHERE user_id = ?", (user_id,))
            outfits = [dict(row) for row in cur.fetchall()]
            conn.close()
        except Exception as e:
            print(f"Error: {e}")
    
    return jsonify({"outfits": outfits, "total": len(outfits)})

@app.route('/api/outfits/<int:user_id>', methods=['POST'])
def save_outfit(user_id):
    """Save outfit"""
    data = request.json
    
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database connection failed"}), 500
    
    try:
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO outfits (user_id, outfit_data)
            VALUES (?, ?)
        """, (user_id, json.dumps(data)))
        conn.commit()
        conn.close()
        return jsonify({"status": "saved", "outfit_id": f"outfit_{int(datetime.now().timestamp())}"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ─── ROUTES: ADMIN ─────────────────────────────────────────────
@app.route('/api/admin/stats', methods=['GET'])
def admin_stats():
    """Get admin statistics"""
    return jsonify({
        "total_users": 3,
        "total_outfits": 247,
        "total_wardrobe_items": 89,
        "active_trends": 6,
        "status": "running"
    })

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "ok", "message": "StyleSense API running", "version": "1.0.0"})

# ─── INITIALIZATION ─────────────────────────────────────────────
if __name__ == '__main__':
    print("🎨 Initializing StyleSense Backend...")
    init_db()
    print("✅ Database initialized")
    print(f"🔑 Using Gemini API Key: {GEMINI_API_KEY[:20]}...")
    print("\n🚀 Starting Flask server on http://localhost:5000")
    print("📚 API Documentation available at http://localhost:5000/\n")
    app.run(debug=True, host='0.0.0.0', port=5000)
