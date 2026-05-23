#!/bin/bash
# 🚀 QUICK START SCRIPT
# Run this to setup and test the app in one go!

echo "🎬 IMDB Movie Database - Django Debugging Practice"
echo "=================================================="
echo ""

# Check if we're in the right directory
if [ ! -f "manage.py" ]; then
    echo "❌ ERROR: Please run this script from the moviedb_app directory"
    echo "cd /Users/rishisrivastava/Downloads/HackerRank_Debugging/moviedb_app"
    exit 1
fi

echo "📦 Step 1: Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

echo "✓ Virtual environment created"
echo ""

echo "📥 Step 2: Installing dependencies..."
pip install -r requirements.txt > /dev/null 2>&1
echo "✓ Dependencies installed"
echo ""

echo "🗄️  Step 3: Setting up database..."
python manage.py makemigrations > /dev/null 2>&1
python manage.py migrate > /dev/null 2>&1
echo "✓ Database created"
echo ""

echo "🎬 Step 4: Loading sample movie data..."
python manage.py shell < load_sample_data.py
echo ""

echo "=================================================="
echo "✅ SETUP COMPLETE!"
echo "=================================================="
echo ""
echo "🚀 To start the server, run:"
echo "   python manage.py runserver"
echo ""
echo "📝 To test endpoints, run in another terminal:"
echo "   python test_endpoints.py"
echo ""
echo "📚 For documentation, read:"
echo "   - QUICK_START.md (setup)"
echo "   - DOCUMENTATION_INDEX.md (navigation)"
echo "   - BUGS_GUIDE.md (all bugs explained)"
echo ""
echo "Happy debugging! 🎯"
