#!/bin/bash

 

# EcoLoop AI - Quick Fix Script for Local Deployment Issues

# This script fixes common deployment errors

 

set -e  # Exit on error

 

echo "🔧 EcoLoop AI - Local Deployment Fix Script"

echo "============================================"

echo ""

 

# Navigate to backend

cd "$(dirname "$0")/backend"

 

echo "📝 Step 1: Fixing Backend Configuration..."

 

# Check if .env exists

if [ ! -f ".env" ]; then

    echo "❌ .env file not found! Creating from template..."

    cp .env.example .env

    echo "⚠️  IMPORTANT: Edit backend/.env and add your API tokens!"

    echo "   - REPLICATE_API_TOKEN (from https://replicate.com/account/api-tokens)"

    echo "   - Supabase credentials (from 'supabase start' output)"

    echo ""

    echo "❌ Cannot proceed without .env configuration. Exiting."

    exit 1

fi

 

# Check for common .env issues

if grep -q "REPLICATE_TOKEN=" .env && ! grep -q "REPLICATE_API_TOKEN=" .env; then

    echo "🔄 Found REPLICATE_TOKEN, converting to REPLICATE_API_TOKEN..."

    sed -i.bak 's/REPLICATE_TOKEN=/REPLICATE_API_TOKEN=/g' .env

    echo "✅ Fixed: REPLICATE_TOKEN → REPLICATE_API_TOKEN"

fi

 

if grep -q "your_replicate_token_here" .env; then

    echo "⚠️  WARNING: You still have placeholder values in .env"

    echo "   Please edit backend/.env and add your actual Replicate API token"

fi

 

# Verify Supabase is running

echo ""

echo "📝 Step 2: Checking Supabase..."

if ! command -v supabase &> /dev/null; then

    echo "❌ Supabase CLI not found! Install from: https://supabase.com/docs/guides/cli"

    exit 1

fi

 

# Check if Supabase is running

if ! curl -s http://127.0.0.1:54321/health > /dev/null 2>&1; then

    echo "❌ Supabase is not running!"

    echo "   Run: cd backend && supabase start"

    exit 1

fi

 

echo "✅ Supabase is running"

 

# Navigate to frontend

cd ../frontend

 

echo ""

echo "📝 Step 3: Fixing Frontend Configuration..."

 

# Create .env if it doesn't exist

if [ ! -f ".env" ]; then

    echo "📝 Creating frontend .env from template..."

    cat > .env << 'EOF'

# API Configuration for Local Development

NEXT_PUBLIC_API_URL=http://localhost:8000/api

EOF

    echo "✅ Created frontend/.env"

else

    echo "✅ Frontend .env exists"

fi

 

# Check for .env.local which might override settings

if [ -f ".env.local" ]; then

    echo "⚠️  Found .env.local - checking for conflicts..."

    if grep -q "NEXT_PUBLIC_API_URL" .env.local; then

        API_URL=$(grep "NEXT_PUBLIC_API_URL" .env.local | cut -d '=' -f2)

        echo "   .env.local sets API_URL to: $API_URL"

        if [[ "$API_URL" != "http://localhost:8000/api" ]]; then

            echo "   ⚠️  This may cause 404 errors!"

            echo "   Recommended: NEXT_PUBLIC_API_URL=http://localhost:8000/api"

        fi

    fi

fi

 

# Clear Next.js cache

if [ -d ".next" ]; then

    echo "🧹 Clearing Next.js cache..."

    rm -rf .next

    echo "✅ Cache cleared"

fi

 

echo ""

echo "✅ Configuration fixes complete!"

echo ""

echo "📋 Next Steps:"

echo "   1. Edit backend/.env and add your Replicate API token"

echo "   2. Ensure Supabase credentials in backend/.env are correct"

echo "   3. Start the backend: cd backend && python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"

echo "   4. Start the frontend: cd frontend && npm run dev"

echo ""

echo "🔗 Access the app at: http://localhost:3000"