# Law Firm Landing Page

A professional, modern single-page website designed for law firms. Features a clean, sophisticated design with smooth scrolling, animated elements, and responsive layout.

## 🎨 Design Features

- **Single-page scrolling layout** with smooth navigation
- **Professional color scheme** inspired by legal industry standards (navy blue, gold accents)
- **Responsive design** that works on desktop, tablet, and mobile devices
- **Animated elements** with scroll-triggered effects
- **Modern typography** using Playfair Display and Source Sans 3
- **Interactive components** with hover effects and transitions

## 📁 Project Structure

```
├── index.html       # Main HTML file
├── styles.css       # All styling and animations
├── script.js        # Interactive functionality
├── server.py        # Python development server
└── README.md        # This file
```

## 🚀 Running the Website

### Method 1: Using Python Server (Recommended)

The easiest way to run the website locally:

```bash
python server.py
```

Or specify a custom port:

```bash
python server.py 8080
```

The server will:
- Automatically open your default browser
- Serve the website at `http://localhost:8000` (or your specified port)
- Watch for changes (just refresh your browser to see updates)

### Method 2: Direct File Opening

You can also open `index.html` directly in your web browser:
- Right-click on `index.html`
- Select "Open with" → Your preferred browser

**Note:** Some features may work better with a proper server.

## 📝 Sections Overview

### 1. **Header/Hero Section**
- Eye-catching hero with gradient background
- Animated title and subtitle
- Call-to-action button (currently a placeholder "CTA")
- Smooth scroll indicator

### 2. **About Us Section**
- Company description with lorem ipsum text
- Four feature cards with icons:
  - Expertise
  - Client-Focused
  - Results-Driven
  - Integrity
- Statistics showcase (Years Experience, Cases Handled, Success Rate, Availability)

### 3. **Contact Section**
- Three contact methods:
  - Email: contact@lawfirm.com
  - Phone: +1 (555) 123-4567
  - Address: 123 Legal Street, Suite 456, City, State 12345
- Clean, professional layout with icons

## 🎨 Customization Guide

### Updating Content

#### Change Company Name
Edit `index.html` line 18:
```html
<div class="nav-brand">Your Firm Name</div>
```

#### Update Contact Information
Edit the contact section in `index.html` (around lines 200-230):
```html
<a href="mailto:your-email@example.com">your-email@example.com</a>
<a href="tel:+1234567890">+1 (234) 567-890</a>
```

#### Replace Lorem Ipsum Text
Find and replace all instances of lorem ipsum in `index.html` with your actual content.

### Changing Colors

All colors are defined in `styles.css` at the top using CSS variables:

```css
:root {
    --primary-navy: #1a2744;      /* Main dark blue */
    --secondary-navy: #2c3e5c;    /* Secondary blue */
    --accent-blue: #4a6fa5;       /* Light blue accent */
    --gold-accent: #d4af37;       /* Gold accent color */
    --white: #ffffff;
    --off-white: #f8f9fa;
}
```

Simply change these hex values to your preferred colors.

### Adding Your Logo

Replace the text brand with an image in `index.html`:
```html
<div class="nav-brand">
    <img src="your-logo.png" alt="Your Firm Name" style="height: 40px;">
</div>
```

### Changing Fonts

The website uses Google Fonts (Playfair Display and Source Sans 3). To change:

1. Go to [Google Fonts](https://fonts.google.com/)
2. Select your preferred fonts
3. Replace the `<link>` tag in `index.html` head section
4. Update font-family references in `styles.css`

## 🔧 Technical Details

### Technologies Used
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with animations
- **JavaScript** - Interactive features
- **Python 3** - Development server

### Browser Compatibility
- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

### Performance Features
- Optimized CSS animations
- Intersection Observer for efficient scroll animations
- Smooth scrolling behavior
- Responsive images and layouts

## 📱 Responsive Breakpoints

- **Desktop**: 1200px+
- **Tablet**: 768px - 1199px
- **Mobile**: < 768px

## 🎯 Key Features

1. **Smooth Navigation** - Click any nav link to smoothly scroll to that section
2. **Scroll Animations** - Elements fade in as you scroll down the page
3. **Hover Effects** - Interactive cards and buttons with smooth transitions
4. **Number Counters** - Statistics animate when scrolled into view
5. **Parallax Effect** - Hero section has subtle parallax scrolling
6. **Mobile Responsive** - Fully functional on all device sizes

## 🔄 Making Updates

After editing any files:
1. Save your changes
2. Refresh your browser (Ctrl+R or Cmd+R)
3. Changes will appear immediately

## 📞 Next Steps

To make this website production-ready:

1. **Replace all placeholder content** with your actual firm information
2. **Add real images** (team photos, office photos, etc.)
3. **Update the CTA button** to link to a contact form or booking system
4. **Add your logo** to the navigation
5. **Customize colors** to match your brand
6. **Set up hosting** (GitHub Pages, Netlify, Vercel, or traditional web hosting)
7. **Register a domain name**
8. **Add SEO meta tags** for better search engine visibility
9. **Implement analytics** (Google Analytics, etc.)
10. **Add a privacy policy and terms of service**

## 🆘 Troubleshooting

**Server won't start:**
- Make sure Python 3 is installed: `python --version`
- Try a different port: `python server.py 8080`

**Animations not working:**
- Check browser console for JavaScript errors (F12)
- Ensure all files are in the same directory

**Styling looks broken:**
- Verify `styles.css` is in the same folder as `index.html`
- Check that the CSS link in HTML is correct

## 📄 License

This is a custom template. Feel free to modify and use for your law firm.

---

**Created with modern web technologies and attention to detail.**
