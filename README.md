# Explore Morocco — Django Web App

A simple, beautiful web application to discover Morocco's destinations, culture, and gallery. It includes user authentication, a blog, events, user profiles, and an admin panel for content management. This README is written for reviewers and testers.

## Live demo / Repository
- Repository: https://github.com/vapeasnl/explore-morocco-django

## Quick summary
- Purpose: Centralize travel and cultural content about Morocco (cities, events, articles, and images) in a single, easy-to-use site.
- Stack: Django 5.x, Bootstrap (templates), SQLite (development)

## Features
- Home page with hero, featured destinations, tips, and embedded video
- Destinations, Culture, Gallery, and Contact pages
- User authentication: register, login, logout, edit profile, change password
- Events: viewable by all; admins/staff can add, edit, or delete events
- Blog: authenticated users can publish posts, comment, and like posts; authors can edit/delete their posts
- Profile pages per user
- Admin panel for site management

## Pages (for reviewers)
- `/` — Home: overview, featured destinations, travel tips, video, testimonials
- `/destinations/` — List of destinations
- `/destinations/<slug>/` — Destination detail (images, description, weather integration)
- `/events/` — Events list
- `/events/<id>/` — Event detail
- `/blog/` — Blog index
- `/blog/<slug>/` — Blog post detail
- `/gallery/` — Image gallery
- `/profile/` — Logged-in user profile and favorites
- `/accounts/login/`, `/accounts/register/`, `/accounts/logout/` — Authentication

## Setup (local development)
1. Clone the repo

```bash
git clone https://github.com/vapeasnl/explore-morocco-django.git
cd explore-morocco-django
```

2. Create & activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Install Pillow (image handling) and widget_tweaks if not installed

```bash
pip install Pillow django-widget-tweaks
```

5. Run migrations

```bash
python manage.py migrate
```

6. (Optional) Create a superuser for admin access

```bash
python manage.py createsuperuser
```

7. Run development server

```bash
python manage.py runserver
```

8. Visit http://127.0.0.1:8000/

## Developer notes
- Static files: templates use Bootstrap and local static files in `static/`
- Media (uploads): development serves media from `/media/`. See `settings.py` for `MEDIA_ROOT` and `MEDIA_URL`.
- If you see errors about `Pillow` or `widget_tweaks`, install them in your virtualenv as shown above.

## Testing / Review checklist
When reviewing, please verify the following:

- Home page loads and hero image/video appears
- Cities/destinations list displays and detail pages load
- Events list and event detail pages load and show data
- Blog list and posts load; create an account to test post creation (if allowed)
- Profile page shows user info; favorites work if logged in
- Admin panel accessible to superuser at `/admin/` and can manage content

## Production notes
- Do not commit uploaded media to Git. Use cloud object storage (S3, DigitalOcean Spaces) for production media.
- For production, use proper SECRET_KEY and DEBUG=False; set allowed hosts and configure static/media serving.

## Credits
- Built with Django and Bootstrap. Images in templates are from Unsplash (demo). Replace with your own images as needed.

