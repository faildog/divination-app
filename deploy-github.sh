#!/bin/bash
# GitHub Pages 部署脚本

echo "🚀 开始部署到 GitHub Pages..."

# 检查是否配置了 git
if ! git config user.name &> /dev/null; then
    echo "❌ 请先配置 git 用户名"
    echo "运行：git config --global user.name '你的用户名'"
    exit 1
fi

if ! git config user.email &> /dev/null; then
    echo "❌ 请先配置 git 邮箱"
    echo "运行：git config --global user.email '你的邮箱'"
    exit 1
fi

# 创建 GitHub 仓库（需要 gh CLI 或手动创建）
if command -v gh &> /dev/null; then
    echo "📦 使用 GitHub CLI 创建仓库..."
    gh repo create divination-app --public --source=. --push
else
    echo "⚠️ 未检测到 GitHub CLI，需要手动创建仓库"
    echo ""
    echo "请按以下步骤操作："
    echo "1. 访问 https://github.com/new"
    echo "2. 仓库名：divination-app"
    echo "3. 设为 Public"
    echo "4. 点击 Create repository"
    echo ""
    
    # 初始化 git 仓库
    git init
    git add .
    git commit -m "Initial commit: 梅花易数算卦小程序"
    
    echo "5. 然后运行以下命令（替换 YOUR_USERNAME 为你的 GitHub 用户名）："
    echo "   git remote add origin https://github.com/YOUR_USERNAME/divination-app.git"
    echo "   git branch -M main"
    echo "   git push -u origin main"
    echo ""
    echo "6. 最后开启 GitHub Pages："
    echo "   Settings → Pages → Source → 选择 main 分支 → Save"
fi

echo "✅ 部署完成！"
