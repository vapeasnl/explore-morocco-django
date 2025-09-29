
# Explore Morocco - Django Website

A beautiful web application to discover Morocco's destinations, culture, and gallery, with user authentication, blog, events, and user profiles.

## Features
- Home page with hero section
- Destinations, Culture, Gallery, and Contact pages
- User authentication (register, login, logout)
- Responsive and aesthetic design (Bootstrap)
- **Events:** Admins can add, edit, or delete events. All users can view events.
- **Blog:** Authenticated users can publish posts, comment, and like posts. Only the author can edit or delete their own posts.
- **Profile:** Each user has a profile page with their info.
- **Admin Panel:** Admins can manage all content and users.
- **User Roles:**
  - **Admin/Staff:** Can manage events and all content.
  - **User:** Can create blog posts, comment, like, and edit their own content.

## Setup Instructions

1. **Clone the repository**
2. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Run migrations:**
   ```bash
   python manage.py migrate
   ```
5. **Create a superuser (optional, for admin features):**
   ```bash
   python manage.py createsuperuser
   ```
6. **Run the development server:**
   ```bash
   python manage.py runserver
   ```
7. **Visit** `http://127.0.0.1:8000/` in your browser.

## Pages
- `/` : Home
- `/destinations/` : Destinations
- `/culture/` : Culture
- `/gallery/` : Gallery
- `/contact/` : Contact
- `/events/` : Events (admin can add/edit/delete)
- `/blog/` : Blog (users can publish, comment, like)
- `/profile/` : User profile
- `/accounts/login/` : Login
- `/accounts/register/` : Register
- `/accounts/logout/` : Logout

## Customization
- Edit templates in `templates/main/`, `templates/accounts/`, `templates/events/`, and `templates/blog/` for content and style.
- Add your own images and information as needed.

---
**Made with Django 5.2.5**

---
Let me know if you want to add more features, permissions, or custom user roles!
