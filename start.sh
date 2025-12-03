#!/bin/bash

# Script để chạy cả Streamlit app và notification checker

echo "🚀 Starting AI Schedule Assistant..."
echo ""

# Activate virtual environment nếu có
if [ -d "venv" ]; then
    echo "🔧 Activating virtual environment..."
    source venv/bin/activate
fi

# Chạy cron.py ở background
echo "📢 Starting notification checker..."
python cron.py &
CRON_PID=$!
echo "✅ Notification checker started (PID: $CRON_PID)"
echo ""

# Chạy streamlit app
echo "🌐 Starting Streamlit app..."
streamlit run app.py

# Khi streamlit dừng, kill cron.py
echo ""
echo "🛑 Stopping notification checker..."
kill $CRON_PID 2>/dev/null
echo "✅ All processes stopped"
