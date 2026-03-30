#!/bin/bash
# 梅花易数算卦小程序启动脚本

echo "🔮 正在启动梅花易数算卦小程序..."

# 检查是否安装了 Python
if ! command -v python3 &> /dev/null; then
    echo "❌ 未找到 Python3，请先安装 Python3"
    exit 1
fi

# 检查是否安装了 streamlit
if ! python3 -c "import streamlit" 2>/dev/null; then
    echo "📦 正在安装依赖..."
    pip3 install -r requirements.txt
fi

# 启动程序
echo "✨ 启动成功！请在浏览器中访问显示地址"
streamlit run main.py --server.address 0.0.0.0 --server.port 8501
