# 🐍 Deploying Tourney on PythonAnywhere (Step-by-Step Guide)

PythonAnywhere is a fantastic cloud platform designed specifically for hosting Python applications. A free Beginner account allows you to run one web application at:

```text
https://ajasnizam.pythonanywhere.com/
```

This guide will walk you through setting up your project step-by-step.

---

## 📋 Quick Deployment Checklist

Before starting, make sure you have:
* [ ] A **GitHub** account with your code pushed to your repository: `https://github.com/ajasnizam/Tourney.git`
* [ ] A free **PythonAnywhere** Beginner account.

---

## 🛠️ Step 1: Create a PythonAnywhere Account

Create a free account here:
👉 **[www.pythonanywhere.com](https://www.pythonanywhere.com/)**

---

## 💻 Step 2: Clone Your Repository

We will pull your code directly from GitHub into PythonAnywhere.

1. Log in to your PythonAnywhere account.
2. Go to the **Consoles** tab and start a new **Bash** console.
3. Run the following commands:

```bash
git clone --depth 1 https://github.com/ajasnizam/Tourney.git
cd Tourney
```

> [!TIP]
> Using `--depth 1` creates a shallow clone. This keeps your repository size small, which is helpful for keeping within PythonAnywhere's free storage limit.

---

## 📦 Step 3: Create a Python Virtual Environment

Use the same Python version that you plan to select later in PythonAnywhere's Web Tab (Python 3.10 is recommended).

Run these commands in your Bash console:

```bash
mkvirtualenv --python=/usr/bin/python3.10 tourney-venv
pip install -r requirements.txt
```

> [!NOTE]
> If Python 3.10 is not available in your account, run the command with a newer version (e.g. `python3.11`), and make sure you select the matching Python version when creating your Web App.

---

## 🗄️ Step 4: Prepare the Database and Static Files

Initialize your database tables, load standard demo entries, and compile your CSS styles/images:

```bash
python manage.py migrate
python seed_data.py
python manage.py collectstatic --noinput
```

### 🔑 Seeding Accounts Pre-Installed:
* **Admin Dashboard**: `admin` / `admin123`
* **User Account**: `user` / `user123`
* **Turf Owner Account**: `turf` / `turf123`

---

## 🌐 Step 5: Create the Web App on PythonAnywhere

1. Go to your PythonAnywhere Dashboard and click the **Web** tab (top right).
2. Click **Add a new web app**.
3. Choose **Manual configuration** (do NOT choose Django, as we need to customize the setup).
4. Select the same **Python version** you used in Step 3.
5. In the **Virtualenv** section, set the path to:
   ```text
   /home/ajasnizam/.virtualenvs/tourney-venv
   ```

---

## 📄 Step 6: Configure the WSGI File

1. On the **Web** tab, look for the **Code** section and click the link to your **WSGI configuration file**. It will look like:
   `/var/www/ajasnizam_pythonanywhere_com_wsgi.py`
2. Erase everything in that file.
3. Paste the contents of your WSGI example file: [pythonanywhere_wsgi.py.example](file:///c:/Users/ajasn/OneDrive/Desktop/Tourney-main/Tourney-main/deployment/pythonanywhere_wsgi.py.example).
4. Double check that the username and settings look correct:
   ```python
   PROJECT_DIR = "/home/ajasnizam/Tourney"
   os.environ["DJANGO_ALLOWED_HOSTS"] = "ajasnizam.pythonanywhere.com"
   os.environ["DJANGO_CSRF_TRUSTED_ORIGINS"] = "https://ajasnizam.pythonanywhere.com"
   # Replace the key below with a long random password for production safety
   os.environ["DJANGO_SECRET_KEY"] = "replace-this-with-a-long-random-secret-key"
   ```
5. Click **Save** (top right of the editor).

---

## 📂 Step 7: Map Static & Media Folders

To ensure your images, icons, styles, and CSS render correctly, configure directory mapping on the **Web** tab under the **Static files** section:

| URL Path | Directory Path | Description |
| :--- | :--- | :--- |
| `/static/` | `/home/ajasnizam/Tourney/staticfiles` | Points to collected CSS, JS, and theme assets |
| `/media/` | `/home/ajasnizam/Tourney/media` | Points to user-uploaded images and turf photos |

---

## 🚀 Step 8: Reload and Launch!

1. Go to the top of the **Web** tab page.
2. Click the green **Reload** button.
3. Your application is now live at:  
   👉 **[https://ajasnizam.pythonanywhere.com/](https://ajasnizam.pythonanywhere.com/)**

---

## 🛠️ Troubleshooting

### ❓ Styles, CSS, or images are not loading
* Run this command in your PythonAnywhere Bash console to compile assets:
  ```bash
  python manage.py collectstatic --noinput
  ```
* Ensure your **Static files** directory mappings on the Web tab match the paths in Step 7 exactly.
* Click **Reload** to apply the changes.

### ❓ "DisallowedHost" Error
Make sure your environment variable matches your domain name in the WSGI file:
```python
os.environ["DJANGO_ALLOWED_HOSTS"] = "ajasnizam.pythonanywhere.com"
```

### ❓ "CSRF verification failed" on form submit
Make sure the origin matches your HTTPS URL exactly in the WSGI file:
```python
os.environ["DJANGO_CSRF_TRUSTED_ORIGINS"] = "https://ajasnizam.pythonanywhere.com"
```
