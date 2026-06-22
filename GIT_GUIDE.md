# 📦 Git Guide - Push Your Voice Agent Project to GitHub

## 🚀 Quick Start (5 Minutes)

### Step 1: Initialize Git Repository
```bash
# Navigate to your project directory
cd "c:/Voice agents"

# Initialize git (if not already done)
git init

# Check status
git status
```

### Step 2: Add All Files
```bash
# Add all files to staging
git add .

# Check what will be committed
git status
```

### Step 3: Create First Commit
```bash
# Commit with a message
git commit -m "Initial commit: Day 1 Voice Agent Course complete"
```

### Step 4: Create GitHub Repository
1. Go to https://github.com
2. Click the **+** icon (top right) → **New repository**
3. Name it: `voice-agent-course` (or your preferred name)
4. **Don't** initialize with README (we already have one)
5. Click **Create repository**

### Step 5: Connect to GitHub
```bash
# Add remote repository (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/voice-agent-course.git

# Verify remote was added
git remote -v
```

### Step 6: Push to GitHub
```bash
# Push to GitHub (first time)
git push -u origin main

# If you get an error about 'master' vs 'main', try:
git branch -M main
git push -u origin main
```

**Done! 🎉** Your project is now on GitHub!

---

## 📋 Detailed Step-by-Step Guide

### Prerequisites

1. **Git installed**: Check with `git --version`
   - If not installed: Download from https://git-scm.com/

2. **GitHub account**: Sign up at https://github.com

3. **Git configured**: Set your name and email
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "your.email@example.com"
   ```

---

## 🔧 Complete Setup Process

### 1. Initialize Git in Your Project

```bash
# Open PowerShell or Terminal
cd "c:/Voice agents"

# Initialize git repository
git init

# You should see: "Initialized empty Git repository in..."
```

### 2. Check What Files Will Be Committed

```bash
# See all files
git status

# You should see:
# - Untracked files (red)
# - Files to be committed (green after git add)
```

### 3. Review .gitignore

Your `.gitignore` file is already set up to exclude:
- ✅ `.env` (API keys - NEVER commit these!)
- ✅ `venv/` (virtual environment)
- ✅ `__pycache__/` (Python cache)
- ✅ `*.pyc` (compiled Python)
- ✅ Audio files (can be large)
- ✅ Model files (very large)

**Important**: Make sure `.env` is in `.gitignore` before committing!

### 4. Stage All Files

```bash
# Add all files
git add .

# Or add specific files
git add README.md
git add Day1-Architecture/
git add shared/

# Check what's staged
git status
```

### 5. Create Your First Commit

```bash
# Commit with descriptive message
git commit -m "Initial commit: Voice Agent Development Course

- Day 1: Architecture and system design complete
- 5 exercises with full implementations
- Shared utilities for audio processing
- Comprehensive documentation
- Setup and quick start guides"

# Verify commit
git log --oneline
```

### 6. Create GitHub Repository

**Option A: Via GitHub Website**
1. Go to https://github.com
2. Click **+** → **New repository**
3. Repository name: `voice-agent-course`
4. Description: "8-Day Voice Agent Development Course - Build production-ready voice AI"
5. **Public** or **Private** (your choice)
6. **Don't** check "Initialize with README"
7. Click **Create repository**

**Option B: Via GitHub CLI** (if installed)
```bash
gh repo create voice-agent-course --public --source=. --remote=origin
```

### 7. Connect Local to GitHub

```bash
# Add remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/voice-agent-course.git

# Verify
git remote -v
# Should show:
# origin  https://github.com/YOUR_USERNAME/voice-agent-course.git (fetch)
# origin  https://github.com/YOUR_USERNAME/voice-agent-course.git (push)
```

### 8. Push to GitHub

```bash
# Rename branch to 'main' (if needed)
git branch -M main

# Push to GitHub
git push -u origin main

# Enter GitHub credentials when prompted
```

**First time pushing?** You might need to authenticate:
- **HTTPS**: Enter username and Personal Access Token (not password!)
- **SSH**: Set up SSH keys first

---

## 🔐 Authentication Setup

### Option 1: Personal Access Token (Recommended)

1. Go to GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Click **Generate new token (classic)**
3. Name: "Voice Agent Course"
4. Expiration: 90 days (or your preference)
5. Scopes: Check **repo** (full control of private repositories)
6. Click **Generate token**
7. **Copy the token** (you won't see it again!)
8. Use this token as your password when pushing

### Option 2: SSH Keys

```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your.email@example.com"

# Copy public key
cat ~/.ssh/id_ed25519.pub

# Add to GitHub:
# Settings → SSH and GPG keys → New SSH key
# Paste the key and save

# Change remote to SSH
git remote set-url origin git@github.com:YOUR_USERNAME/voice-agent-course.git
```

---

## 📝 Common Git Commands

### Daily Workflow

```bash
# Check status
git status

# Add changes
git add .                    # Add all
git add file.py             # Add specific file
git add Day1-Architecture/  # Add directory

# Commit changes
git commit -m "Add Day 2 ASR implementation"

# Push to GitHub
git push

# Pull latest changes
git pull
```

### Viewing History

```bash
# View commit history
git log
git log --oneline           # Compact view
git log --graph --oneline   # Visual graph

# View changes
git diff                    # Unstaged changes
git diff --staged          # Staged changes
```

### Branching

```bash
# Create new branch
git branch day2-asr

# Switch to branch
git checkout day2-asr

# Create and switch in one command
git checkout -b day2-asr

# List branches
git branch

# Merge branch
git checkout main
git merge day2-asr

# Delete branch
git branch -d day2-asr
```

---

## 🎯 Recommended Workflow

### For Each Day of the Course

```bash
# 1. Create a branch for the day
git checkout -b day2-asr

# 2. Work on the exercises
# ... create files, write code ...

# 3. Commit frequently
git add Day2-ASR/
git commit -m "Add Whisper ASR implementation"

git add Day2-ASR/02_live_transcription.py
git commit -m "Add live transcription demo"

# 4. Push branch to GitHub
git push -u origin day2-asr

# 5. When day is complete, merge to main
git checkout main
git merge day2-asr
git push

# 6. Optional: Delete branch
git branch -d day2-asr
git push origin --delete day2-asr
```

---

## 🚨 Important: What NOT to Commit

### Never Commit These Files:

```bash
# API Keys and Secrets
.env
secrets.json
credentials.json

# Virtual Environment
venv/
env/
ENV/

# Large Files
*.wav
*.mp3
models/
*.pt
*.pth

# System Files
.DS_Store
Thumbs.db
__pycache__/
*.pyc
```

**These are already in your `.gitignore`** ✅

### If You Accidentally Committed Secrets:

```bash
# Remove from git but keep locally
git rm --cached .env

# Commit the removal
git commit -m "Remove .env from git"

# Push
git push

# IMPORTANT: Rotate your API keys immediately!
# The old keys are still in git history
```

---

## 📊 Project Structure on GitHub

After pushing, your GitHub repo will look like:

```
voice-agent-course/
├── README.md                    ← Main page
├── SETUP.md
├── QUICKSTART.md
├── requirements.txt
├── .gitignore
│
├── Day1-Architecture/
│   ├── README.md
│   ├── 01_audio_test.py
│   ├── 02_simple_voice_loop.py
│   ├── 03_architecture_demo.py
│   ├── 04_latency_benchmark.py
│   ├── 05_vad_asr_demo.py
│   ├── VAD_ASR_EXPLAINED.md
│   └── AUDIO_CONCEPTS_EXPLAINED.md
│
├── Day2-ASR/
├── Day3-TTS/
├── ... (other days)
│
└── shared/
    ├── utils/
    └── configs/
```

---

## 🎨 Make Your Repo Look Professional

### 1. Add Topics (Tags)
On GitHub repo page:
- Click ⚙️ (Settings gear) next to "About"
- Add topics: `voice-ai`, `speech-recognition`, `python`, `whisper`, `tts`, `llm`, `voice-agent`

### 2. Add Description
- "8-Day comprehensive course to build production-ready voice agents from scratch"

### 3. Add Website (Optional)
- Link to documentation or demo

### 4. Enable GitHub Pages (Optional)
- Settings → Pages → Source: main branch
- Your README will be visible as a website!

---

## 🔄 Keeping Your Repo Updated

### After Completing Each Day:

```bash
# Add new files
git add Day2-ASR/

# Commit with clear message
git commit -m "Complete Day 2: ASR with Whisper

- Implement Whisper transcription
- Add VAD integration
- Create live transcription demo
- Add comprehensive documentation"

# Push to GitHub
git push
```

### Update README Progress:

Edit `README.md` to show progress:
```markdown
## Progress
- ✅ Day 1: Architecture (Complete)
- ✅ Day 2: ASR (Complete)
- 🔄 Day 3: TTS (In Progress)
- ⏳ Day 4: LLM Integration
- ⏳ Day 5: Tools & Memory
- ⏳ Day 6: Real-time Streaming
- ⏳ Day 7: Production Architecture
- ⏳ Day 8: Final Project
```

---

## 🆘 Troubleshooting

### Problem: "fatal: not a git repository"
```bash
# Solution: Initialize git
git init
```

### Problem: "remote origin already exists"
```bash
# Solution: Remove and re-add
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/voice-agent-course.git
```

### Problem: "failed to push some refs"
```bash
# Solution: Pull first, then push
git pull origin main --rebase
git push
```

### Problem: "Authentication failed"
```bash
# Solution: Use Personal Access Token, not password
# Generate token at: GitHub → Settings → Developer settings → Personal access tokens
```

### Problem: Large files rejected
```bash
# Solution: Add to .gitignore
echo "large_file.wav" >> .gitignore
git rm --cached large_file.wav
git commit -m "Remove large file"
git push
```

---

## 📚 Additional Resources

- **Git Documentation**: https://git-scm.com/doc
- **GitHub Guides**: https://guides.github.com/
- **Git Cheat Sheet**: https://education.github.com/git-cheat-sheet-education.pdf
- **Interactive Git Tutorial**: https://learngitbranching.js.org/

---

## ✅ Checklist Before Pushing

- [ ] `.env` file is in `.gitignore`
- [ ] No API keys in code
- [ ] Virtual environment (`venv/`) is excluded
- [ ] Large files (audio, models) are excluded
- [ ] All code is tested and working
- [ ] README is up to date
- [ ] Commit messages are clear and descriptive

---

## 🎉 You're Ready!

Your voice agent course is now on GitHub and ready to share with the world!

**Next steps:**
1. Share your repo URL with others
2. Continue building Days 2-8
3. Keep committing and pushing regularly
4. Build an amazing portfolio project!

**Your repo URL will be:**
`https://github.com/YOUR_USERNAME/voice-agent-course`

Happy coding! 🚀