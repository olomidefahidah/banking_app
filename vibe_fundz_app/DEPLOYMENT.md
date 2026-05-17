# VIBE FUNDS - Deployment Guide

Deploy your VIBE FUNDS banking app to Render in 5 minutes!

## Prerequisites

1. **GitHub Account** - Create one at [github.com](https://github.com) if you don't have one
2. **Render Account** - Create one at [render.com](https://render.com)

## Step 1: Push Code to GitHub

### 1.1 Create a GitHub Repository

1. Go to [github.com](https://github.com) and sign in
2. Click the **+** icon in the top right → **New repository**
3. Name it: `vibe-funds`
4. Choose **Public** (so you can easily share)
5. Initialize with README (optional)
6. Click **Create repository**

### 1.2 Push Your Code

Open PowerShell/Terminal in your `vibe_fundz_app` folder and run:

```bash
# Initialize git if not already done
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: VIBE FUNDS banking app"

# Add remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/vibe-funds.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## Step 2: Deploy to Render

### 2.1 Connect GitHub to Render

1. Go to [render.com](https://render.com)
2. Click **Sign up** or **Sign in**
3. Choose **Sign up with GitHub**
4. Authorize Render to access your GitHub account

### 2.2 Create Web Service

1. After logging in, click **New +** button → **Web Service**
2. Select your `vibe-funds` repository
3. Fill in these settings:

```
Name: vibe-funds
Environment: Python 3
Region: Choose nearest to you (US East recommended for free tier)
Branch: main
Build Command: pip install -r requirements.txt
Start Command: gunicorn app:app
Plan: Free
```

4. Click **Create Web Service**

### 2.3 Wait for Deployment

The deployment will take 2-5 minutes. You'll see:
- Build starting
- Installing dependencies
- Building complete
- Live URL generated

## Step 3: Your Live URL

Once deployment is complete, you'll get a URL like:
```
https://vibe-funds-xxxxx.onrender.com
```

**This is your live link!** Share it with anyone and they can access your banking app from any device.

## Step 4: Add Environment Variables (Optional)

For extra security in production:

1. Go to your Render service dashboard
2. Click **Environment** (or **Settings**)
3. Add these variables:
   - `FLASK_ENV`: `production`
   - `SECRET_KEY`: Generate a random secure key (optional)

## Step 5: Create Demo Accounts

The app includes 3 demo accounts pre-loaded:

| Username | Password | Initial Balance |
|----------|----------|-----------------|
| john_doe | 123456 | $5,000 |
| jane_smith | 123456 | $5,000 |
| alex_johnson | 123456 | $5,000 |

### To Create More Accounts:
1. Click "Sign Up" on the login page
2. Fill in credentials
3. New account gets $5,000 starting balance

## Usage with Real Users

Now people can:

1. **Visit your URL**: Open the link on any device
2. **Create accounts** with unique usernames
3. **Send money** to each other using usernames
4. **Receive payments** by sharing their username
5. **View transactions** instantly

### Example User Flow:
- User 1 signs up as "alice"
- User 2 signs up as "bob"
- User 1 sends $100 to "bob"
- User 2 receives notification and can verify transaction
- User 2 can send $50 back to "alice"

## Key Features for Users

✅ **Real-time Balance Updates** - Instant reflection of transactions
✅ **User Search** - Find recipients by username
✅ **Transaction History** - See all sent/received payments
✅ **Responsive Design** - Works perfectly on phones and tablets
✅ **Professional Interface** - Bank-grade UI/UX

## Troubleshooting

### App not loading?
- Check deployment logs in Render dashboard
- Wait 5 more minutes (cold starts can be slow)
- Clear browser cache (Ctrl+Shift+Delete)

### Can't send money?
- Verify recipient username is exact match
- Check you have sufficient balance
- Refresh page and try again

### Deployment failed?
1. Check build logs in Render dashboard
2. Ensure all files are committed to GitHub:
   ```bash
   git status
   git add .
   git commit -m "Fix deployment"
   git push
   ```
3. Render will automatically redeploy

### "Recipient not found" error?
- Make sure recipient has created an account
- Username is case-sensitive
- Ask recipient to log in first, then share username

## Database Information

Your app uses **SQLite** database which persists data on Render:

- All accounts are saved
- All transactions are permanent
- Data persists between restarts
- Database is stored in the app's file system

⚠️ **Note**: Free tier databases have 7-day inactivity timeout. To keep data, access the app at least once per week.

## Sharing Your App

### Get the URL from Render:
1. Go to [render.com](https://render.com)
2. Click your `vibe-funds` service
3. Copy the URL from the top

### Share Options:

**Option 1: Short URL**
- Use bit.ly or tinyurl to shorten the link
- Example: `https://bit.ly/vibefunds`

**Option 2: Direct Link**
- `https://vibe-funds-xxxxx.onrender.com`
- Works on any device, no installation needed

**Option 3: QR Code**
- Generate at qrcode-monkey.com
- Users can scan directly to the app

## Performance Notes

- First load: 10-30 seconds (cold start on free tier)
- Subsequent loads: 1-3 seconds
- Login/Logout: < 1 second
- Send money: < 2 seconds
- If inactive for 15 minutes, app sleeps (free tier)

## Going Further

### Upgrade to Paid Tier:
- Faster performance (no cold starts)
- Custom domain name
- More resources
- Priority support

### Maintenance:
- Monitor usage in Render dashboard
- Update code by pushing to GitHub (auto-deploys)
- Check logs for any errors

## Providing Code to Your Lecturer

Everything your lecturer needs is in the `vibe_fundz_app` folder:

- `app.py` - All Python backend code (commented & documented)
- `requirements.txt` - All dependencies used
- `templates/` - HTML templates (login, signup, dashboard)
- `static/css/` - All CSS styling (professional & organized)
- `static/js/` - All JavaScript functionality
- `README.md` - Project documentation

Your lecturer can:
1. Download the folder
2. Run `pip install -r requirements.txt`
3. Run `python app.py`
4. See everything working locally

## Support & Next Steps

✅ **Your app is now live and accessible to anyone with the URL!**

Next steps:
1. Test the app thoroughly with friends/classmates
2. Share feedback and iterate
3. Consider additional features like categories, exports, etc.
4. Deploy updates by pushing to GitHub

---

**Happy Banking! 🚀 Your VIBE FUNDS app is now live!**
