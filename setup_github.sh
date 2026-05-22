#!/bin/bash

# GitHub Setup Script for NSE Earnings Analyzer

echo "=============================================="
echo "NSE Earnings Analyzer - GitHub Setup"
echo "=============================================="
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install git first."
    exit 1
fi

# Check if gh CLI is installed
if ! command -v gh &> /dev/null; then
    echo "⚠️  GitHub CLI (gh) is not installed."
    echo "For easier setup, install it: brew install gh"
    echo "Or continue with manual setup"
    echo ""
    USE_GH_CLI=false
else
    echo "✅ GitHub CLI detected"
    USE_GH_CLI=true
fi

# Initialize git if needed
if [ ! -d .git ]; then
    echo ""
    echo "📦 Initializing git repository..."
    git init
    echo "✅ Git repository initialized"
else
    echo "✅ Git repository already exists"
fi

# Create reports directory
mkdir -p reports
touch reports/.gitkeep

# Add all files
echo ""
echo "📝 Adding files to git..."
git add .
echo "✅ Files staged"

# Check if there are changes to commit
if git diff --staged --quiet; then
    echo "ℹ️  No changes to commit"
else
    echo ""
    echo "💾 Creating initial commit..."
    git commit -m "Initial commit: NSE Earnings Analyzer with GitHub Actions

Features:
- Daily automated earnings analysis for NSE stocks
- GitHub Actions workflow for cloud execution
- Excel report generation with comprehensive metrics
- 30 major NSE stocks coverage
- Multi-dimensional analysis (valuation, growth, profitability)
"
    echo "✅ Initial commit created"
fi

# Check if remote origin exists
if git remote get-url origin &> /dev/null; then
    echo ""
    echo "✅ Remote origin already configured:"
    git remote get-url origin

    read -p "Do you want to push to this remote? (y/n): " push_choice
    if [ "$push_choice" = "y" ]; then
        echo "📤 Pushing to remote..."
        git push -u origin main || git push -u origin master
        echo "✅ Code pushed to GitHub"
    fi
else
    echo ""
    echo "🌐 Setting up GitHub remote..."

    if [ "$USE_GH_CLI" = true ]; then
        # Check if logged in
        if gh auth status &> /dev/null; then
            echo "✅ Already authenticated with GitHub"

            read -p "Enter repository name (default: nse-earnings-analyzer): " repo_name
            repo_name=${repo_name:-nse-earnings-analyzer}

            read -p "Make repository public? (y/n, default: y): " visibility
            visibility=${visibility:-y}

            if [ "$visibility" = "y" ]; then
                vis_flag="--public"
            else
                vis_flag="--private"
            fi

            echo ""
            echo "🚀 Creating GitHub repository..."
            gh repo create "$repo_name" $vis_flag --source=. --remote=origin --push

            if [ $? -eq 0 ]; then
                echo ""
                echo "✅ Repository created and code pushed!"
                echo "🔗 Repository URL:"
                gh repo view --web
            else
                echo "❌ Failed to create repository"
                echo "You can create it manually at: https://github.com/new"
            fi
        else
            echo "⚠️  Not authenticated with GitHub CLI"
            echo "Run: gh auth login"
            echo "Or create repository manually at: https://github.com/new"
        fi
    else
        echo ""
        echo "📋 Manual Setup Instructions:"
        echo ""
        echo "1. Go to: https://github.com/new"
        echo "2. Repository name: nse-earnings-analyzer"
        echo "3. Choose Public or Private"
        echo "4. Don't initialize with README (we already have files)"
        echo "5. Click 'Create repository'"
        echo ""
        echo "6. Then run these commands:"
        echo ""
        read -p "Enter your GitHub username: " github_user
        echo ""
        echo "   git remote add origin https://github.com/$github_user/nse-earnings-analyzer.git"
        echo "   git branch -M main"
        echo "   git push -u origin main"
        echo ""
        read -p "Do you want to add the remote now? (y/n): " add_remote

        if [ "$add_remote" = "y" ]; then
            git remote add origin "https://github.com/$github_user/nse-earnings-analyzer.git"
            git branch -M main
            echo ""
            read -p "Ready to push? (y/n): " do_push
            if [ "$do_push" = "y" ]; then
                git push -u origin main
                echo "✅ Code pushed to GitHub!"
            fi
        fi
    fi
fi

echo ""
echo "=============================================="
echo "✅ Setup Complete!"
echo "=============================================="
echo ""
echo "Next Steps:"
echo ""
echo "1. 🌐 Go to your repository on GitHub"
echo "2. 📋 Click 'Actions' tab"
echo "3. ✅ Enable workflows (if prompted)"
echo "4. ⚙️  Go to Settings → Actions → General"
echo "5. 📝 Scroll to 'Workflow permissions'"
echo "6. ✓  Select 'Read and write permissions'"
echo "7. 💾 Save changes"
echo "8. ▶️  Go back to Actions and click 'Run workflow' to test"
echo ""
echo "📚 For detailed documentation, see:"
echo "   - GITHUB_ACTIONS_SETUP.md"
echo "   - README.md"
echo ""
echo "🎉 Your analyzer will now run daily at 9:00 AM IST!"
echo ""
