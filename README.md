# 🎬 FlixFinder - Movie Recommendation System  

> *“Discover movies you'll love — your personal AI-powered movie matchmaker!”*  

##  Overview

**FlixFinder** is a smart **Movie Recommendation Web App** built using **Python (Flask)** for the backend and **HTML, CSS, JavaScript** for the frontend.  
It lets users **search movies, sign up, log in, and explore trending titles** — all beautifully displayed with posters, ratings, and overviews using data from the **OMDb API**.

---

##  Features

 Beautiful, responsive frontend (HTML + CSS + JS)  
 Flask backend with OMDb API integration  
 Real-time movie search  
 Login and Signup functionality (local JSON storage)  
 Poster, year, rating, and overview display  
Spinner loader while fetching movies  
Clean, modern interface  

---

## 🗂️ Project Structure

movie-recommendation/
│
├── templates/
│ └── index.html # Frontend UI
│
├── static/
│ ├── style.css # Custom styling
│ └── script.js # JS for modal & search
│
├── app.py # Flask backend
├── users.json # Stores registered users
├── .env # API key (OMDb)
├── requirements.txt # Dependencies
└── README.md # Project documentation


---

## ⚙️ Setup & Run Instructions (for VS Code)

Follow these simple steps 👇  

### 1️-Open the Folder
Open **VS Code → File → Open Folder → select `movie-recommendation`**

---

### 2️-Create Virtual Environment (optional but good practice)
```bash
python -m venv venv


Activate it:

Windows:

venv\Scripts\activate


macOS/Linux:

source venv/bin/activate

3️- Install Required Packages
pip install flask python-dotenv requests

4-Add API Key

Create a file named .env inside your project folder and paste this:

OMDB_API_KEY=your_api_key_here


👉 You can get a free key from https://www.omdbapi.com/apikey.aspx

5- Run the App

In VS Code terminal:

python app.py


If successful, you’ll see:

 * Running on http://127.0.0.1:5000


Now open that URL in your browser 🌐

* How It Works

User opens homepage
Enters a movie name (e.g. Inception)
Flask fetches data from OMDb API
Results are displayed dynamically (title, poster, rating, description)
Users can log in or sign up to personalize experience

🧩 Example API Calls

Search movies:

https://www.omdbapi.com/?apikey=your_api_key_here&s=inception


Single movie details:

https://www.omdbapi.com/?apikey=your_api_key_here&t=inception

🚀 Future Enhancements

🔹 Add Firebase or MongoDB for real database
🔹 User-specific movie history
🔹 AI-based recommendation system
🔹 Add favorites & watchlist
🔹 Enhanced UI with Tailwind or Bootstrap
 Troubleshooting
Error	Cause	Fix
ModuleNotFoundError: flask	Flask not installed	pip install flask
KeyError: 'OMDB_API_KEY'	Missing .env file	Add .env with your key
API not working	Invalid API key	Get new key from OMDb site
JSON error on signup	Corrupt users.json	Delete file & restart app
 Credits

Backend: Flask (Python)
Frontend: HTML, CSS, JavaScript
Data Source: OMDb API
Icons: Font Awesome

Author
Developed by Komal Upreti
 Passionate about Web Development & AI Integration 
