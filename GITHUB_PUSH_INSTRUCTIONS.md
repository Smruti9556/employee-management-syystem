# How to Push Code to GitHub Manually

## Current Status
✅ Git repository initialized
✅ Files committed locally
✅ Remote repository configured: https://github.com/Smruti9556/employee-management-syystem.git

## Method 1: Using Personal Access Token (Recommended)

### Step 1: Create a Personal Access Token
1. Go to https://github.com/settings/tokens
2. Click **"Generate new token"** → **"Generate new token (classic)"**
3. Give it a name: `Employee Management System`
4. Select scope: **`repo`** (check the box)
5. Click **"Generate token"**
6. **COPY THE TOKEN** (you won't see it again!)

### Step 2: Update Remote URL with Token
Open PowerShell/Command Prompt in your project folder and run:

```powershell
git remote set-url origin https://YOUR_TOKEN@github.com/Smruti9556/employee-management-syystem.git
```

Replace `YOUR_TOKEN` with the token you copied.

### Step 3: Push the Code
```powershell
git push -u origin main
```

When prompted for password, paste your token (not your GitHub password).

---

## Method 2: Using SSH (Alternative)

### Step 1: Check if you have SSH key
```powershell
ls ~/.ssh
```

### Step 2: Generate SSH key (if you don't have one)
```powershell
ssh-keygen -t ed25519 -C "your_email@example.com"
```
Press Enter to accept default location. You can set a passphrase or leave it empty.

### Step 3: Add SSH key to GitHub
1. Copy your public key:
   ```powershell
   cat ~/.ssh/id_ed25519.pub
   ```
2. Go to https://github.com/settings/keys
3. Click **"New SSH key"**
4. Paste your key and save

### Step 4: Change remote to SSH
```powershell
git remote set-url origin git@github.com:Smruti9556/employee-management-syystem.git
```

### Step 5: Push
```powershell
git push -u origin main
```

---

## Method 3: Using GitHub Desktop (Easiest)

1. Download: https://desktop.github.com/
2. Install and sign in with your GitHub account
3. File → Add Local Repository
4. Browse to: `C:\Users\Smruti Ranjan Swain\assignment 1`
5. Click "Publish repository"
6. Uncheck "Keep this code private" if you want it public
7. Click "Publish repository"

---

## Method 4: Manual Upload via GitHub Web Interface

If you prefer not to use Git commands:

1. Go to https://github.com/Smruti9556/employee-management-syystem
2. Click **"uploading an existing file"** or **"Add file"** → **"Upload files"**
3. Drag and drop these files:
   - `employee_management_system.py`
   - `README.md`
4. Scroll down, add commit message: "Initial commit: Employee Management System"
5. Click **"Commit changes"**

---

## Quick Command Reference

```powershell
# Check current status
git status

# Check remote configuration
git remote -v

# View commit history
git log

# Push to GitHub (after authentication is set up)
git push -u origin main
```

---

## Troubleshooting

### Error: Permission denied
- Make sure you're authenticated with the correct GitHub account (Smruti9556)
- Use Personal Access Token instead of password
- Check if you have write access to the repository

### Error: Repository not found
- Verify the repository URL is correct
- Make sure the repository exists on GitHub
- Check if you're logged into the correct GitHub account

### Error: Authentication failed
- Generate a new Personal Access Token
- Make sure token has `repo` scope
- Use token as password when prompted

---

## Files Ready to Push

✅ `employee_management_system.py` - Main Python script
✅ `README.md` - Documentation

Optional files (you can add these too):
- `example_interactions.txt`
- `demo_output.txt`
- `PROJECT_CHECKLIST.txt`

To add more files:
```powershell
git add .
git commit -m "Add documentation files"
git push origin main
```

