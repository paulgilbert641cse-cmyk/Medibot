#!/bin/bash

# Medibot Setup Script
echo "🏥 Setting up Medibot..."

# Check if Python is installed
if ! command -v python &> /dev/null; then
    echo "❌ Python is not installed. Please install Python 3.8+ first."
    exit 1
fi

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 18+ first."
    exit 1
fi

echo "✅ Prerequisites check passed"

# Setup backend
echo "🔧 Setting up backend..."
cd backend
pip install -r requirements.txt
echo "✅ Backend dependencies installed"

# Setup frontend
echo "🔧 Setting up frontend..."
cd ../medibot
npm install
echo "✅ Frontend dependencies installed"

echo "🎉 Setup complete!"
echo ""
echo "To start the application:"
echo "1. Backend: cd backend && python app.py"
echo "2. Frontend: cd medibot && npm run dev"
echo "3. Open http://localhost:3000"