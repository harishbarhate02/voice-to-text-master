# Deployment Guide

This guide covers deploying the Voice to Text application using Vercel (frontend) and Render (backend).

## Prerequisites

- GitHub account
- Vercel account (free tier available at vercel.com)
- Render account (free tier available at render.com)

## Step 1: Push to GitHub

If you haven't already, push your code to GitHub:

```bash
git add .
git commit -m "Prepare for deployment"
git push origin master
```

## Step 2: Deploy Backend to Render

1. **Go to [Render Dashboard](https://dashboard.render.com/)**

2. **Create a New Web Service**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Select the `voice-to-text` repository

3. **Configure the Service**
   - **Name**: `voice-to-text-backend` (or your choice)
   - **Root Directory**: `backend`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python app.py`
   - **Instance Type**: `Free`

4. **Add Environment Variables**
   - Click "Advanced" → "Add Environment Variable"
   - Add: `CORS_ORIGIN` = `*` (temporarily; we'll update this after deploying frontend)
   - Add: `PORT` = `10000` (Render default)

5. **Deploy**
   - Click "Create Web Service"
   - Wait for deployment to complete
   - Copy your backend URL (e.g., `https://voice-to-text-backend.onrender.com`)

## Step 3: Deploy Frontend to Vercel

1. **Go to [Vercel Dashboard](https://vercel.com/dashboard)**

2. **Import Project**
   - Click "Add New" → "Project"
   - Import your GitHub repository
   - Select the `voice-to-text` repository

3. **Configure the Project**
   - **Framework Preset**: Vite
   - **Root Directory**: `frontend`
   - **Build Command**: `npm run build` (default)
   - **Output Directory**: `dist` (default)

4. **Add Environment Variable**
   - Click "Environment Variables"
   - Add: `VITE_API_URL` = `https://your-backend-url.onrender.com` (use your Render backend URL)

5. **Deploy**
   - Click "Deploy"
   - Wait for deployment to complete
   - Copy your frontend URL (e.g., `https://voice-to-text.vercel.app`)

## Step 4: Update CORS Settings

1. **Go back to Render Dashboard**
2. **Select your backend service**
3. **Environment** → Edit `CORS_ORIGIN`
4. **Update to your Vercel URL**: `https://voice-to-text.vercel.app`
5. **Save Changes** (this will trigger a redeploy)

## Step 5: Test Your Deployment

1. Visit your Vercel frontend URL
2. Test voice recording (may need HTTPS for microphone access)
3. Test file upload
4. Test PDF download

## Important Notes

### ffmpeg Requirement
Render includes ffmpeg by default, so audio conversion should work without additional configuration.

### Free Tier Limitations
- **Render**: Services may spin down after 15 minutes of inactivity (first request may be slow)
- **Vercel**: Generous free tier for frontend hosting

### HTTPS for Microphone
Modern browsers require HTTPS for microphone access. Both Vercel and Render provide HTTPS by default.

## Troubleshooting

### CORS Errors
- Verify `CORS_ORIGIN` in Render matches your Vercel URL exactly
- Check browser console for specific error messages

### Backend Not Responding
- Render free tier spins down after inactivity - first request takes ~30 seconds
- Check Render logs for errors

### Audio Transcription Fails
- Ensure ffmpeg is available (check Render logs)
- Verify file formats are supported (MP3, MP4, WAV)

## Alternative: Deploy Both to Render

If you prefer deploying both frontend and backend to Render:

1. Deploy backend as described above
2. For frontend:
   - Create a new Static Site on Render
   - Root Directory: `frontend`
   - Build Command: `npm run build`
   - Publish Directory: `dist`
   - Add environment variable: `VITE_API_URL`
