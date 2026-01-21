# Setup GitHub Credentials

## 🔐 Current Issue

You're authenticated as `EinarMontalvo` but need to push to `cbwalls4579-a11y/soccana`.

## ✅ Solution: Use Personal Access Token

### Step 1: Create Personal Access Token

1. **Go to GitHub Settings**: https://github.com/settings/tokens
   - If pushing as `cbwalls4579-a11y`, log in to that account first
   - Or use `EinarMontalvo` account if you have access to the repo

2. **Generate New Token**:
   - Click **"Generate new token (classic)"**
   - Name: `soccana-push`
   - Expiration: Choose (90 days recommended)
   - **Select scope**: Check `repo` (full control)
   - Click **"Generate token"**
   - **COPY THE TOKEN IMMEDIATELY** (you won't see it again!)

### Step 2: Configure Git Credential Helper

```bash
cd /root/soccana

# Store credentials permanently
git config --global credential.helper store

# Or use cache (temporary, 15 minutes)
git config --global credential.helper cache
```

### Step 3: Push with Token

```bash
git push -u origin main
```

When prompted:
- **Username**: `cbwalls4579-a11y` (or `EinarMontalvo` if you have access)
- **Password**: **Paste your Personal Access Token** (not your GitHub password!)

The credentials will be saved for future pushes.

## 🔑 Alternative: Use SSH (More Secure)

### Step 1: Generate SSH Key

```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your-email@example.com"

# Press Enter to accept default location
# Optionally set a passphrase for extra security
```

### Step 2: Add SSH Key to GitHub

```bash
# Display your public key
cat ~/.ssh/id_ed25519.pub

# Copy the output, then:
# 1. Go to: https://github.com/settings/keys
# 2. Click "New SSH key"
# 3. Title: "Soccana Project"
# 4. Paste the key
# 5. Click "Add SSH key"
```

### Step 3: Change Remote to SSH

```bash
cd /root/soccana
git remote set-url origin git@github.com:cbwalls4579-a11y/soccana.git
git push -u origin main
```

## 🔄 Update Existing Credentials

If you have wrong credentials stored:

```bash
# Remove stored credentials
git credential-cache exit
rm ~/.git-credentials 2>/dev/null

# Or edit stored credentials
nano ~/.git-credentials
# Remove the old entry

# Then push again (will prompt for new credentials)
git push -u origin main
```

## 📝 Quick Setup Commands

```bash
cd /root/soccana

# 1. Configure credential helper
git config --global credential.helper store

# 2. Push (will prompt for credentials)
git push -u origin main

# Enter:
# Username: cbwalls4579-a11y (or EinarMontalvo)
# Password: <your personal access token>
```

## ⚠️ Important Notes

1. **Never use your GitHub password** - Always use Personal Access Token
2. **Token expires** - You'll need to regenerate if it expires
3. **Store securely** - Don't share your token
4. **Repo access** - Make sure your account has write access to the repository

## ✅ Verify Setup

After setting up:

```bash
# Test connection
git ls-remote https://github.com/cbwalls4579-a11y/soccana.git

# Should show repository info without errors
```

## 🚀 Ready to Push

Once credentials are configured:

```bash
cd /root/soccana
git push -u origin main
```

---

**Need help?** Follow the Personal Access Token method above - it's the easiest! 🔑
