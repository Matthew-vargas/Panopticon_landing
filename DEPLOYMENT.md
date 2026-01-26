# Panopticon Privacy Law - Landing Page

Professional landing page for Panopticon Privacy Law, P.C. - A law firm specializing in civil privacy litigation.

## 🚀 Heroku Deployment Guide

### Prerequisites
- Git installed
- Heroku CLI installed ([download here](https://devcenter.heroku.com/articles/heroku-cli))
- Heroku account created

### Deployment Steps

#### 1. Initialize Git Repository (if not already done)
```bash
git init
git add .
git commit -m "Initial commit"
```

#### 2. Login to Heroku
```bash
heroku login
```

#### 3. Create Heroku App
```bash
heroku create panopticon-privacy-law
```
(Or use any available name)

#### 4. Deploy to Heroku
```bash
git push heroku main
```
(If your branch is named `master`, use `git push heroku master`)

#### 5. Open Your Live Site
```bash
heroku open
```

### Important Files for Heroku

- **Procfile** - Tells Heroku to run `server.py`
- **requirements.txt** - Python dependencies (none needed currently)
- **runtime.txt** - Specifies Python 3.11.7
- **server.py** - Python web server that serves the static files

### Local Development

Run locally:
```bash
python server.py
```

Then open: http://localhost:8000

### Project Structure

```
.
├── index.html              # Main HTML file
├── styles.css              # All CSS styling
├── script.js               # JavaScript functionality
├── hero-background-desktop.png  # Desktop hero image
├── hero-background-mobile.png   # Mobile hero image
├── server.py               # Python web server
├── Procfile                # Heroku process file
├── requirements.txt        # Python dependencies
├── runtime.txt             # Python version
├── .gitignore             # Git ignore rules
└── DEPLOYMENT.md          # This file
```

## 📝 Making Updates

### Update Content
1. Edit HTML/CSS/JS files locally
2. Test with `python server.py`
3. Commit changes: `git add . && git commit -m "Update content"`
4. Deploy: `git push heroku main`

### View Logs
```bash
heroku logs --tail
```

### Check App Status
```bash
heroku ps
```

## 🔧 Troubleshooting

### App Not Starting
Check logs:
```bash
heroku logs --tail
```

### Port Issues
The app automatically uses Heroku's PORT environment variable. No configuration needed.

### Build Failed
Ensure all required files are committed:
- Procfile
- requirements.txt
- runtime.txt
- server.py

## 📞 Contact Information

**Email:** jwrabetz@panopticon.law  
**Phone:** (612)-207-8517

## 🎨 Features

- Fully responsive design (desktop, tablet, mobile)
- Mobile hamburger menu
- Smooth scrolling navigation
- Professional color scheme
- Optimized hero images for different screen sizes

---

**© 2026 Panopticon Privacy Law, P.C. All rights reserved.**
