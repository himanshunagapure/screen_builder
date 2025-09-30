#!/bin/bash

# AI Screen Builder - Development Setup Script

echo "🚀 Setting up AI Screen Builder MVP..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed."
    exit 1
fi

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is required but not installed."
    exit 1
fi

echo "✅ Python and Node.js are installed"

# Setup Backend
echo "📦 Setting up backend dependencies..."
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    cp env.example .env
    echo "📝 Created .env file. Please add your OpenAI API key."
fi

cd ..

# Setup Frontend
echo "📦 Setting up frontend dependencies..."
cd frontend
npm install

cd ..

echo "🎉 Setup complete!"
echo ""
echo "To start the application:"
echo "1. Add your OpenAI API key to backend/.env"
echo "2. Start backend: cd backend && source venv/bin/activate && uvicorn main:app --reload"
echo "3. Start frontend: cd frontend && npm start"
echo ""
echo "The application will be available at http://localhost:3000"
