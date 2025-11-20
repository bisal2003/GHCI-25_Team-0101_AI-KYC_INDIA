# Setup Guide - AI-Powered KYC Solution

## Table of Contents
1. [System Requirements](#system-requirements)
2. [Installation](#installation)
3. [Configuration](#configuration)
4. [Development](#development)
5. [Production Deployment](#production-deployment)
6. [Troubleshooting](#troubleshooting)

---

## System Requirements

### Minimum Requirements
- **Operating System:** Windows 10/11, macOS 10.15+, or Linux
- **Node.js:** v16.0.0 or higher
- **npm:** v8.0.0 or higher (comes with Node.js)
- **RAM:** 4GB minimum, 8GB recommended
- **Disk Space:** 500MB for project files and dependencies
- **Browser:** Modern browser (Chrome 90+, Firefox 88+, Safari 14+, Edge 90+)

### Recommended Development Tools
- **VS Code** - Code editor with React extensions
- **Git** - Version control
- **Chrome DevTools** - Debugging and inspection
- **React Developer Tools** - Browser extension for React debugging

---

## Installation

### Step 1: Install Node.js

#### Windows
1. Download Node.js from [nodejs.org](https://nodejs.org/)
2. Run the installer
3. Verify installation:
```bash
node --version
npm --version
```

#### macOS
Using Homebrew:
```bash
brew install node
```

#### Linux (Ubuntu/Debian)
```bash
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt-get install -y nodejs
```

### Step 2: Clone the Repository

```bash
git clone https://github.com/bisal2003/GHCI-25_Team-0101_AI-KYC_INDIA.git
cd GHCI-25_Team-0101_AI-KYC_INDIA/frontened/ghci
```

### Step 3: Install Dependencies

```bash
npm install
```

This will install all required packages:
- React 19.2.0
- React Router DOM
- Lucide React (icons)
- Vite (build tool)
- ESLint (linting)

### Step 4: Verify Installation

```bash
npm run dev
```

The application should start at `http://localhost:5173`

---

## Configuration

### Environment Variables

Create a `.env` file in the `frontened/ghci` directory:

```env
# API Configuration
VITE_API_URL=http://localhost:3000/api
VITE_API_KEY=your_api_key_here

# Environment
VITE_ENV=development

# Feature Flags
VITE_ENABLE_ANALYTICS=false
VITE_ENABLE_DEBUG=true
```

### Vite Configuration

The `vite.config.js` file is already configured. You can customize it:

```javascript
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    open: true, // Automatically open browser
    cors: true
  },
  build: {
    outDir: 'dist',
    sourcemap: true
  }
})
```

---

## Development

### Available Scripts

#### Start Development Server
```bash
npm run dev
```
- Starts Vite dev server
- Hot Module Replacement (HMR) enabled
- Opens at `http://localhost:5173`

#### Build for Production
```bash
npm run build
```
- Creates optimized production build
- Output in `dist/` folder
- Minified and optimized

#### Preview Production Build
```bash
npm run preview
```
- Serves the production build locally
- Test before deployment

#### Lint Code
```bash
npm run lint
```
- Runs ESLint
- Checks code quality
- Identifies issues

### Development Workflow

1. **Start the dev server**
   ```bash
   npm run dev
   ```

2. **Make changes to source files**
   - Components in `src/components/`
   - Pages in `src/pages/`
   - Styles in `src/App.css`

3. **View changes instantly**
   - HMR updates automatically
   - No manual refresh needed

4. **Test your changes**
   - Check all pages
   - Verify responsiveness
   - Test interactions

5. **Lint your code**
   ```bash
   npm run lint
   ```

---

## Production Deployment

### Build the Application

```bash
npm run build
```

This creates a `dist/` folder with optimized production files.

### Deployment Options

#### Option 1: Netlify

1. Install Netlify CLI:
   ```bash
   npm install -g netlify-cli
   ```

2. Deploy:
   ```bash
   netlify deploy --prod
   ```

3. Follow the prompts to configure

#### Option 2: Vercel

1. Install Vercel CLI:
   ```bash
   npm install -g vercel
   ```

2. Deploy:
   ```bash
   vercel --prod
   ```

#### Option 3: GitHub Pages

1. Update `vite.config.js`:
   ```javascript
   export default defineConfig({
     base: '/GHCI-25_Team-0101_AI-KYC_INDIA/',
     // ... other config
   })
   ```

2. Build:
   ```bash
   npm run build
   ```

3. Deploy to GitHub Pages using your preferred method

#### Option 4: Traditional Web Server

1. Build the application:
   ```bash
   npm run build
   ```

2. Copy the `dist/` folder to your web server

3. Configure server to serve `index.html` for all routes

**Nginx Example:**
```nginx
server {
    listen 80;
    server_name your-domain.com;
    root /path/to/dist;
    index index.html;

    location / {
        try_files $uri $uri/ /index.html;
    }
}
```

**Apache Example (.htaccess):**
```apache
<IfModule mod_rewrite.c>
  RewriteEngine On
  RewriteBase /
  RewriteRule ^index\.html$ - [L]
  RewriteCond %{REQUEST_FILENAME} !-f
  RewriteCond %{REQUEST_FILENAME} !-d
  RewriteRule . /index.html [L]
</IfModule>
```

---

## Troubleshooting

### Common Issues

#### Issue 1: npm install fails

**Error:**
```
npm ERR! code ENOENT
```

**Solution:**
- Ensure you're in the correct directory
- Check Node.js installation
- Try deleting `node_modules` and `package-lock.json`, then run `npm install` again

#### Issue 2: Port already in use

**Error:**
```
Port 5173 is already in use
```

**Solution:**
- Kill the process using the port
- Or change the port in `vite.config.js`:
  ```javascript
  server: {
    port: 3000
  }
  ```

#### Issue 3: Module not found errors

**Error:**
```
Cannot find module 'react-router-dom'
```

**Solution:**
```bash
npm install react-router-dom
```

#### Issue 4: Build fails

**Solution:**
1. Clear the cache:
   ```bash
   npm cache clean --force
   ```

2. Delete `node_modules` and `package-lock.json`

3. Reinstall:
   ```bash
   npm install
   ```

4. Try building again:
   ```bash
   npm run build
   ```

#### Issue 5: Styles not loading

**Solution:**
- Verify `App.css` is imported in `App.jsx`
- Check browser console for errors
- Clear browser cache
- Hard refresh (Ctrl+Shift+R)

### Getting Help

If you encounter issues not listed here:

1. Check the browser console for errors
2. Review the terminal output
3. Check the GitHub repository for similar issues
4. Create a new issue with:
   - Error message
   - Steps to reproduce
   - System information
   - Screenshots if applicable

---

## Additional Resources

### Documentation
- [React Documentation](https://react.dev/)
- [Vite Documentation](https://vitejs.dev/)
- [React Router Documentation](https://reactrouter.com/)

### Tutorials
- [React Tutorial](https://react.dev/learn)
- [Vite Guide](https://vitejs.dev/guide/)
- [JavaScript ES6+](https://javascript.info/)

### Tools
- [VS Code](https://code.visualstudio.com/)
- [React DevTools](https://react.dev/learn/react-developer-tools)
- [Chrome DevTools](https://developer.chrome.com/docs/devtools/)

---

## Next Steps

After setup:
1. Explore the codebase
2. Read FEATURES.md for feature details
3. Check the main README.md for project overview
4. Start developing!

---

**Last Updated:** November 20, 2025
**Version:** 1.0.0
