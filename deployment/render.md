# 🚀 Deploying Tourney on Render (Step-by-Step Guide)

Deploying your turf booking website on Render is free, fast, and does not require complex setup. 

This guide is written for beginners and will help you get your website live in minutes.

---

## 📋 Quick Checklist Before You Start

* [ ] A **GitHub** account with your code pushed to a repository.
* [ ] A free **Render** account (sign up at [render.com](https://render.com/)).

---

## 🗄️ Step 1: Choose Your Database

Django needs a database to store bookings, user accounts, and turf details. You have two options:

### Option A: PostgreSQL Database (Recommended)
> [!IMPORTANT]
> **Why use this?** Render's free servers turn off or restart when not in use. If you use SQLite (the default), **all your bookings and users will be deleted** every time the server restarts. Using PostgreSQL ensures your data is saved forever.

1. Go to your Render Dashboard.
2. Click the **New** button (top-right) ➔ Select **PostgreSQL**.
3. Fill in the following details:
   * **Name**: `tourney-db`
   * **Database Name**: `tourney`
   * **User**: `admin`
4. Choose the **Free** tier.
5. Click **Create Database**.
6. Wait 1–2 minutes for the database status to show **Available**.
7. Copy the **Internal Database URL** (we will use this in Step 3).

### Option B: SQLite Database (For quick testing only)
> [!WARNING]
> If you choose this, you don't need to create a database on Render. However, **all data will be wiped out** whenever the application redeploys or restarts. Use this *only* for a quick 5-minute demonstration.

---

## 🌐 Step 2: Create the Web Service

1. Go back to the Render Dashboard.
2. Click **New** ➔ **Web Service**.
3. Select and connect your GitHub repository.
4. Fill in the configuration fields exactly as shown below:

* **Name**: `tourney-booking` (or any website name you like)
* **Language**: `Python`
* **Branch**: `main` (or your default branch)
* **Root Directory**: `Tourney-main`  
  *(**Crucial:** This tells Render that our code is inside the `Tourney-main` folder)*
* **Instance Type**: `Free`

* **Build Command**:
  ```bash
  pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate && python seed_data.py
  ```
  *(**What this does:** Installs Python packages, prepares website images/CSS, sets up database tables, and creates demo accounts)*

* **Start Command**:
  ```bash
  gunicorn turf.wsgi:application
  ```
  *(**What this does:** Starts the production web server)*

---

## 🔑 Step 3: Configure Environment Variables

Environment variables are settings that keep your passwords and secure keys safe.

1. On your Web Service page, click the **Environment** tab.
2. Click **Add Environment Variable** and enter the following settings:

| Key Name | Example Value | What it means |
| :--- | :--- | :--- |
| `DJANGO_SECRET_KEY` | `secure-random-text-here-123456` | A random password to secure cookies |
| `DJANGO_DEBUG` | `0` | Disables debug mode for safety in production |
| `DJANGO_ALLOWED_HOSTS` | `your-service-name.onrender.com` | The domain name of your live website |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | `https://your-service-name.onrender.com` | Allows forms to submit safely over HTTPS |
| `DATABASE_URL` | *Paste the Internal Database URL from Step 1* | Connects Django to PostgreSQL (Leave blank for SQLite) |

> [!WARNING]
> Make sure `DJANGO_CSRF_TRUSTED_ORIGINS` starts with `https://` and has **no slash** at the end.  
> *Example:* `https://tourney-booking.onrender.com`

---

## 🚀 Step 4: Deploy and Launch!

1. Click **Create Web Service** at the bottom of the page.
2. Render will start building the application. This takes about 2–3 minutes.
3. Once the terminal log says **Live**, click the link at the top-left of the Render dashboard to open your site!

### 🔑 Log in with these seeded accounts:
* **Admin Dashboard**: `admin` / `admin123`
* **User Account**: `user` / `user123`
* **Turf Owner Account**: `turf` / `turf123`

---

## 🛠️ Troubleshooting Common Issues

### ❓ The website works, but the styles, colors, and images are missing (unstyled HTML)
* **Fix**: Ensure the environment variable `DJANGO_DEBUG` is set to `0`. The project is configured to automatically serve CSS and images using a package called WhiteNoise only when debug mode is disabled.

### ❓ "CSRF verification failed. Request aborted." error when logging in or submitting forms
* **Fix**: Check your Environment variables. Make sure `DJANGO_CSRF_TRUSTED_ORIGINS` matches your site's URL exactly (e.g. `https://your-app.onrender.com`). It must start with `https://` and must not have a trailing slash `/` at the end.
