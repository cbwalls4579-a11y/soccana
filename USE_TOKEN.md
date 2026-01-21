# How to Use Your GitHub Token

## ✅ Method 1: Push and Enter Token (Recommended)

This is the easiest way. When you push, Git will prompt for credentials and save them:

```bash
cd /root/soccana
git push -u origin main
```

**When prompted:**
- **Username**: `cbwalls4579-a11y` (or `EinarMontalvo` if you have access)
- **Password**: **Paste your Personal Access Token** (not your GitHub password!)

The credential helper will automatically save it for future pushes.

## 🔐 Method 2: Set Token in Remote URL (Quick but Less Secure)

```bash
cd /root/soccana

# Replace YOUR_TOKEN with your actual token
git remote set-url origin https://YOUR_TOKEN@github.com/cbwalls4579-a11y/soccana.git

# Now push (no prompt needed)
git push -u origin main
```

**Note**: This stores the token in the URL. Less secure but convenient.

## 🔄 Method 3: Use Git Credential Fill

```bash
cd /root/soccana

# Fill credentials interactively
echo "protocol=https
host=github.com
username=cbwalls4579-a11y
password=YOUR_TOKEN_HERE" | git credential fill

# Then push
git push -u origin main
```

## 📝 Method 4: Manual Credential File

```bash
# Edit credential file
nano ~/.git-credentials

# Add this line (replace YOUR_TOKEN):
https://cbwalls4579-a11y:YOUR_TOKEN@github.com

# Save and exit (Ctrl+X, Y, Enter)

# Now push
git push -u origin main
```

## 🚀 Quick Start (Easiest)

Just run this and enter your token when prompted:

```bash
cd /root/soccana
git push -u origin main
```

**Enter:**
- Username: `cbwalls4579-a11y`
- Password: `<your token>`

Done! Future pushes won't need the token again.

## ✅ Verify Token is Saved

After pushing successfully, check:

```bash
# Check if credentials are stored
cat ~/.git-credentials

# Should show something like:
# https://cbwalls4579-a11y:ghp_xxxxxxxxxxxx@github.com
```

## 🔍 Test Connection

```bash
# Test if token works
git ls-remote https://github.com/cbwalls4579-a11y/soccana.git

# Should show repository info without errors
```

## ⚠️ Security Notes

1. **Never commit tokens** - They're in `.gitignore` but be careful
2. **Token expires** - You'll need to regenerate if it expires
3. **Store securely** - Don't share your token
4. **Use Method 1** - Most secure, credentials stored encrypted

---

**Ready? Just run: `git push -u origin main` and paste your token when prompted!** 🚀
