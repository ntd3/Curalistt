# Curalist

Turn clusters of YouTube videos and blog links into clean, distraction-free mini-courses. Built with Django and Tailwind CSS.

## Features
- **Playlist to Course:** Paste YouTube URLs or guide links in order—YouTube links auto-embed as responsive players.
- **User Accounts:** Built-in signup, login, and logout powered by `django.contrib.auth`.
- **One Vote Per Account:** Database-enforced unique upvoting (`CourseVote`) that toggles on/off.
- **Progress Tracking:** Per-user lesson completion saved to the database (`LessonProgress`).
- **Course Ownership:** Only a course's author can delete it.

## Tech Stack
- Python / Django 6
- SQLite (default)
- Tailwind CSS (CDN)

## Setup & Run
```bash
# 1. Clone and enter the project
git clone <your-repo-url>
cd curalist

# 2. Install Django
pip install django

# 3. Run migrations
python manage.py migrate

# 4. Start the server
python manage.py runserver