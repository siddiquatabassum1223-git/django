# Company Employee Portal

A Django-based multi-page company portal built to practice the Django MVT
(Model-View-Template) architecture.

## Features

- Home, About, and Contact pages
- Separate views and URLs per page
- Django templates (no hardcoded HTML in views)
- Static CSS styling
- Basic `Employee` model (id, name, email, salary)

## Project Structure

```
company_portal/
│
├── manage.py
├── requirements.txt
├── README.md
│
├── company_portal/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── employees/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── templates/
│   │   └── employees/
│   │       ├── base.html
│   │       ├── home.html
│   │       ├── about.html
│   │       └── contact.html
│   │
│   └── static/
│       └── employees/
│           └── css/
│               └── style.css
│
└── .gitignore
```

## Setup Instructions

1. **Create a virtual environment**

   ```bash
   python -m venv venv
   ```

2. **Activate the virtual environment**

   Windows:
   ```bash
   venv\Scripts\activate
   ```

   Linux/Mac:
   ```bash
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Apply migrations**

   ```bash
   python manage.py migrate
   ```

5. **Run the development server**

   ```bash
   python manage.py runserver
   ```

6. **Visit the site**

   Open `http://127.0.0.1:8000/` in your browser.

## Pages

| URL         | Description                                   |
|-------------|------------------------------------------------|
| `/`         | Home page — company name, welcome message, nav |
| `/about/`   | About page — company info, tech stack, team    |
| `/contact/` | Contact page — email, phone, address           |

## Code Quality Standards

- Follows standard Django project structure
- URLs separated by app
- Templates used instead of hardcoded HTML
- Static files organized under each app
- Follows PEP 8 standards
- Git feature branch workflow used for development

## Git Workflow

```bash
git checkout development
git pull origin development
git checkout -b feature/django-project-setup
```

Commit messages used:

```
feat: create Django company portal project
feat: add employee application
feat: implement templates and static files
docs: add Django setup instructions
```
