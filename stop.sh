#!/bin/bash

# Script để dừng tất cả các process

echo "🛑 Stopping all processes..."

# Dừng streamlit
pkill -f "streamlit run app.py"
echo "✅ Streamlit stopped"

# Dừng cron.py
pkill -f "python3 cron.py"
pkill -f "python cron.py"
echo "✅ Notification checker stopped"

echo ""
echo "✅ All processes stopped successfully"
