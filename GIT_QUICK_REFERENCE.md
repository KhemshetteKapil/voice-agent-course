# 🚀 Git Quick Reference - Voice Agent Project

## ⚡ Super Quick Start (Copy & Paste)

```bash
# 1. Initialize and commit
cd "c:/Voice agents"
git init
git add .
git commit -m "Initial commit: Voice Agent Course Day 1 complete"

# 2. Create GitHub repo at https://github.com/new
# Name it: voice-agent-course

# 3. Connect and push (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/voice-agent-course.git
git branch -M main
git push -u origin main
```

**Done! 🎉**

---

## 📋 Essential Commands

### First Time Setup
```bash
# Configure Git (one time only)
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# Initialize repository
git init

# Check status
git status
```

### Daily Workflow
```bash
# See what changed
git status

# Add files
git add .                           # Add everything
git add filename.py                 # Add specific file
git add Day2-ASR/                   # Add directory

# Commit changes
git commit -m "Your message here"

# Push to GitHub
git push

# Pull latest changes
git pull
```

### Viewing Changes
```bash
# View commit history
git log --oneline

# See what changed
git diff                            # Unstaged changes
git diff --staged                   # Staged changes

# View specific file history
git log --oneline filename.py
```

---

## 🎯 Common Scenarios

### Scenario 1: First Time Push
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/USERNAME/repo.git
git branch -M main
git push -u origin main
```

### Scenario 2: Daily Updates
```bash
# After working on files
git add .
git commit -m "Add Day 2 exercises"
git push
```

### Scenario 3: Undo Mistakes
```bash
# Undo last commit (keep changes)
git reset --soft HEAD~1

# Undo changes to a file
git checkout -- filename.py

# Remove file from staging
git reset HEAD filename.py
```

### Scenario 4: Working with Branches
```bash
# Create and switch to new branch
git checkout -b day2-asr

# Work on files...
git add .
git commit -m "Add ASR implementation"

# Switch back to main
git checkout main

# Merge branch
git merge day2-asr

# Delete branch
git branch -d day2-asr
```

---

## 🔐 Authentication

### Using Personal Access Token
1. GitHub → Settings → Developer settings → Personal access tokens
2. Generate new token (classic)
3. Select scopes: **repo**
4. Copy token
5. Use token as password when pushing

### Using SSH (Alternative)
```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your.email@example.com"

# Copy public key
cat ~/.ssh/id_ed25519.pub

# Add to GitHub: Settings → SSH and GPG keys

# Change remote to SSH
git remote set-url origin git@github.com:USERNAME/repo.git
```

---

## 🚨 Emergency Commands

### Accidentally Committed .env File
```bash
# Remove from git (keep locally)
git rm --cached .env
git commit -m "Remove .env from git"
git push

# IMPORTANT: Rotate your API keys!
```

### Large File Rejected
```bash
# Add to .gitignore
echo "large_file.wav" >> .gitignore

# Remove from git
git rm --cached large_file.wav
git commit -m "Remove large file"
git push
```

### Merge Conflicts
```bash
# Pull latest changes
git pull

# Fix conflicts in files (look for <<<<<<, ======, >>>>>>)
# Edit files to resolve conflicts

# Mark as resolved
git add .
git commit -m "Resolve merge conflicts"
git push
```

### Wrong Commit Message
```bash
# Change last commit message
git commit --amend -m "New message"

# If already pushed
git push --force
```

---

## 📝 Commit Message Templates

### Good Commit Messages
```bash
git commit -m "Add Whisper ASR implementation"
git commit -m "Fix audio normalization bug"
git commit -m "Update README with Day 2 progress"
git commit -m "Refactor VAD class for better performance"
```

### Detailed Commit
```bash
git commit -m "Complete Day 2: ASR Implementation

- Add Whisper transcription
- Implement VAD integration
- Create live transcription demo
- Add comprehensive tests
- Update documentation"
```

---

## 🎨 .gitignore Essentials

Your `.gitignore` should include:
```
# Secrets
.env
*.key
secrets.json

# Virtual Environment
venv/
env/

# Python
__pycache__/
*.pyc
*.pyo

# Audio/Models (large files)
*.wav
*.mp3
models/
*.pt

# OS
.DS_Store
Thumbs.db
```

---

## 🔍 Useful Aliases

Add to `~/.gitconfig`:
```bash
[alias]
    st = status
    co = checkout
    br = branch
    ci = commit
    unstage = reset HEAD --
    last = log -1 HEAD
    visual = log --graph --oneline --all
```

Usage:
```bash
git st              # Instead of git status
git co main         # Instead of git checkout main
git visual          # Pretty commit graph
```

---

## 📊 Check Before Pushing

```bash
# What will be committed?
git status

# What changed?
git diff --staged

# Review commits
git log --oneline -5

# Check remote
git remote -v

# Dry run push
git push --dry-run
```

---

## 🆘 Help Commands

```bash
# Get help for any command
git help <command>
git help commit
git help push

# Quick help
git <command> --help
git commit --help
```

---

## 📱 GitHub CLI (Optional)

Install: https://cli.github.com/

```bash
# Login
gh auth login

# Create repo
gh repo create voice-agent-course --public

# View repo
gh repo view

# Create issue
gh issue create

# Create pull request
gh pr create
```

---

## ✅ Pre-Push Checklist

- [ ] `git status` shows correct files
- [ ] No `.env` or secrets in commit
- [ ] Commit message is clear
- [ ] Code is tested
- [ ] README is updated
- [ ] `.gitignore` is correct

---

## 🎯 Your Project Commands

```bash
# Location
cd "c:/Voice agents"

# Daily workflow
git status
git add .
git commit -m "Progress on Day X"
git push

# View your work
git log --oneline --graph

# Check remote
git remote -v
```

---

## 📞 Quick Help

**Problem**: Can't push  
**Solution**: `git pull` first, then `git push`

**Problem**: Wrong files committed  
**Solution**: `git reset --soft HEAD~1`, fix, recommit

**Problem**: Forgot to add file  
**Solution**: `git add file.py`, `git commit --amend --no-edit`

**Problem**: Need to undo changes  
**Solution**: `git checkout -- filename.py`

---

## 🔗 Resources

- Full Guide: `GIT_GUIDE.md`
- Git Docs: https://git-scm.com/doc
- GitHub Guides: https://guides.github.com/

---

**Keep this file handy for quick reference! 📌**