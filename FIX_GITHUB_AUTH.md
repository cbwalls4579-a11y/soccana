# Fix GitHub Authentication Issues

## 🔐 Problem: Permission Denied (403)

You're getting a 403 error because:
1. Wrong repository URL
2. Authentication issues
3. Repository doesn't exist or you don't have access

## ✅ Solution Options

### Option 1: Create New Repository (Recommended)

1. **Go to GitHub**: https://github.com/new
2. **Create repository** named `soccana` (or your preferred name)
3. **DO NOT** initialize with README
4. **Copy the repository URL**

Then update remote:
```bash
cd /root/soccana

# Remove old remote
git remote remove origin

# Add correct remote (replace with YOUR username and repo name)
git remote add origin https://github.com/YOUR_USERNAME/soccana.git

# Push
git push -u origin main
```

### Option 2: Fix Authentication with Personal Access Token

If the repository exists but you can't authenticate:

1. **Create Personal Access Token**:
   - Go to: https://github.com/settings/tokens
   - Click "Generate new token (classic)"
   - Select scopes: `repo` (full control)
   - Copy the token

2. **Use token for push**:
```bash
# When prompted for password, use the token instead
git push -u origin main
# Username: YOUR_USERNAME
# Password: YOUR_PERSONAL_ACCESS_TOKEN
```

### Option 3: Use SSH Instead of HTTPS

1. **Generate SSH key** (if you don't have one):
```bash
ssh-keygen -t ed25519 -C "your_email@example.com"
cat ~/.ssh/id_ed25519.pub
# Copy and add to GitHub: https://github.com/settings/keys
```

2. **Change remote to SSH**:
```bash
cd /root/soccana
git remote set-url origin git@github.com:YOUR_USERNAME/soccana.git
git push -u origin main
```

### Option 4: Check Repository Ownership

The error shows you're trying to push to `cbwalls4579-a11y/cbwalls4579-a11y.git` but logged in as `EinarMontalvo`.

**Fix**:
```bash
cd /root/soccana

# Check current remote
git remote -v

# If wrong, update it:
git remote set-url origin https://github.com/EinarMontalvo/soccana.git

# Or create new repo under your account
```

## 🚀 Quick Fix Commands

```bash
cd /root/soccana

# 1. Check current remote
git remote -v

# 2. Remove wrong remote
git remote remove origin

# 3. Add correct remote (replace with YOUR details)
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# 4. Verify
git remote -v

# 5. Push (will prompt for credentials)
git push -u origin main
```

## 📝 Step-by-Step: Create New Repo

1. **Create repository on GitHub**:
   - Name: `soccana`
   - Description: "Soccer field keypoint detection"
   - Visibility: Public or Private
   - **DO NOT** check "Initialize with README"

2. **Copy repository URL** from GitHub

3. **Set remote**:
```bash
cd /root/soccana
git remote add origin https://github.com/YOUR_USERNAME/soccana.git
```

4. **Push**:
```bash
git push -u origin main
```

## 🔑 Authentication Methods

### Method 1: Personal Access Token (HTTPS)
- Most common
- Use token as password when prompted
- Token expires, need to regenerate

### Method 2: SSH Key
- More secure
- No password needed after setup
- One-time setup

### Method 3: GitHub CLI
```bash
# Install GitHub CLI
# Then authenticate
gh auth login
git push -u origin main
```

## ⚠️ Common Issues

**Issue**: "Repository not found"
- **Fix**: Repository doesn't exist or wrong URL

**Issue**: "Permission denied"
- **Fix**: Wrong credentials or no access to repo

**Issue**: "Authentication failed"
- **Fix**: Use Personal Access Token instead of password

## ✅ Verify Setup

After fixing, verify:
```bash
# Check remote
git remote -v

# Should show YOUR repository URL

# Test push
git push -u origin main
```

---

**Need help?** Check which option applies to your situation and follow those steps!
