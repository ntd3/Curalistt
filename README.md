# Curalist

Create course playlist based on youtube video urls and share it with the community. Vote on the best ones to get the best playlists for different types of courses.

## Tech Stack
- Python / Django 6
- SQLite (default)
- Tailwind CSS (CDN)

## Setup & Run
```bash
# 1. Clone and enter the project
git clone https://github.com/ntd3/Curalistt.git
cd curalist

# 2. Install Django
pip install django

# 3. Run migrations
python manage.py migrate

# 4. Start the server
python manage.py runserver
