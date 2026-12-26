# TaskFlow – Multi-User To-Do Web Application

TaskFlow is a secure, web-based task management application developed by **Team Jinmaveli** for the **African Technology Forum (ATF) Team Warmup Challenge**.

The application enables users to create and manage personal task lists, organise tasks, assign priorities, set due dates, and track progress through a simple web interface.

TaskFlow uses Django for its backend, PostgreSQL for persistent data storage, and a user-based ownership system to ensure that each user can access only their own task lists and tasks.

---

## Live Application

**Production URL:**  https://tinyurl.com/teamjinmaveli-to-do-app

The application is hosted on Render and uses a PostgreSQL database hosted on Neon.

---

## Features

### 1. User Authentication and Account Management

- User registration with username, email address, and password.
- User login and logout.
- Django's built-in authentication system.
- Password visibility controls on authentication forms.
- Password reset pages and reset workflow.
- Protected dashboard and task-management pages.
- Password validation and secure password hashing.

### 2. Task List Management

- Create personal task lists.
- View available task lists.
- Rename existing task lists.
- Delete task lists.
- Associate each list with its registered owner.

### 3. Task Management

- Create tasks within a task list.
- Edit existing task details.
- Delete tasks.
- Add task descriptions.
- Assign task priorities: Low, Medium, or High.
- Set task due dates.
- Track task progress using three statuses:
  - To Do
  - In Progress
  - Done
- Mark tasks as completed and reopen them.
- Automatically record task completion timestamps.

### 4. Data Security and Persistence

- PostgreSQL database for persistent storage.
- Django ORM for database operations.
- User ownership relationships for lists and tasks.
- Server-side authentication and access control.
- Protection of user-specific task data.
- Environment variables for sensitive configuration.
- Passwords handled by Django's password-hashing system.

---

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | Django 6.1.4 |
| Frontend | HTML5, CSS3, Django Templates |
| Database | PostgreSQL |
| Database Hosting | Neon |
| ORM | Django ORM |
| Authentication | Django Authentication |
| Static File Handling | WhiteNoise |
| Application Server | Gunicorn |
| Hosting and Deployment | Render |
| Version Control | Git and GitHub |

---

## Project Structure

```text
to-do-web-app/
├── accounts/
│   ├── migrations/
│   ├── templates/
│   │   └── accounts/
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── tasks/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── static/
│   └── css/
│       └── style.css
│
├── templates/
│   └── base.html
│
├── .env.example
├── .gitignore
├── build.sh
├── manage.py
├── requirements.txt
└── README.md
```

---

## Getting Started Locally

Follow these instructions to run TaskFlow on your local machine.

### Prerequisites

Ensure that you have installed:

- Python compatible with the project dependencies.
- Git.
- pip.
- PostgreSQL.

### Step 1: Clone the Repository

```bash
git clone https://github.com/JINMAVELI/to-do-web-app.git
cd to-do-web-app
```

### Step 2: Create a Virtual Environment

On Linux or macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

On Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a local `.env` file using the example template.

On Linux or macOS:

```bash
cp .env.example .env
```

On Windows:

```powershell
copy .env.example .env
```

Configure the `.env` file with your local PostgreSQL database credentials:

```dotenv
SECRET_KEY=replace-with-a-secure-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
CSRF_TRUSTED_ORIGINS=
DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432
DB_SSLMODE=prefer
```

**Important configuration notes:**

- Replace the example values with your actual local configuration.
- Generate a secure Django secret key.
- Create the PostgreSQL database and database user before running migrations.
- Use `DB_SSLMODE=require` when your database provider requires SSL.
- Never commit your actual `.env` file, database password, or Django secret key to GitHub.
- The `.env` file is excluded through `.gitignore`.

### Step 5: Apply Database Migrations

```bash
python manage.py migrate
```

### Step 6: Create an Administrator Account (Optional)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an administrator account.

### Step 7: Run the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

**http://127.0.0.1:8000/**

You can now register an account and start using TaskFlow.

---

## Database Configuration

TaskFlow uses PostgreSQL through Django's database backend and ORM.

The database connection is configured using environment variables:

| Variable | Description |
|---|---|
| `DB_NAME` | PostgreSQL database name |
| `DB_USER` | Database username |
| `DB_PASSWORD` | Database password |
| `DB_HOST` | Database hostname |
| `DB_PORT` | Database port, normally 5432 |
| `DB_SSLMODE` | PostgreSQL SSL connection mode |

The production database is hosted on Neon.

Database migrations are managed using Django's migration system.

---

## Testing and Validation

Django provides built-in tools for checking application configuration and running automated tests.

### Run System Checks

```bash
python manage.py check
```

### Run Application Tests

```bash
python manage.py test accounts tasks
```

These commands check Django configuration and execute the account and task application test suites.

---

## Deployment

TaskFlow is deployed using **Render**, with **Neon PostgreSQL** providing persistent database storage.

### Production Infrastructure

| Component | Service |
|---|---|
| Source Code | GitHub |
| Hosting Platform | Render |
| Database Provider | Neon PostgreSQL |
| Application Server | Gunicorn |
| Static File Handling | WhiteNoise |
| Web Framework | Django |

### Build Command

Render uses the repository's `build.sh` script:

```bash
./build.sh
```

The script performs the following operations:

1. Installs dependencies from `requirements.txt`.
2. Collects static files using Django's `collectstatic` command.
3. Applies database migrations.

### Start Command

```bash
gunicorn config.wsgi:application
```

### Production Environment Variables

The following environment variables must be configured in the Render service settings:

```text
SECRET_KEY
DEBUG
ALLOWED_HOSTS
CSRF_TRUSTED_ORIGINS
DB_NAME
DB_USER
DB_PASSWORD
DB_HOST
DB_PORT
DB_SSLMODE
```

Production configuration should use:

- `DEBUG=False`
- A secure Django secret key.
- The correct production hostname in `ALLOWED_HOSTS`.
- The HTTPS application URL in `CSRF_TRUSTED_ORIGINS`.
- Valid Neon PostgreSQL connection credentials.
- SSL mode required by the database provider.

**Security note:** Production credentials must be stored in Render environment settings and must never be committed to the GitHub repository.

---

## Known Limitations

- Password reset pages and the reset workflow are implemented. Production email delivery requires a configured SMTP email provider and valid sender credentials.
- Application availability and performance depend on the hosting and database providers' service plans and resource limits.
- TaskFlow is an ATF warm-up project and may receive further improvements following testing and evaluation.

---

## Future Improvements

Potential enhancements include:

- Automated continuous integration and deployment checks.
- Additional accessibility improvements.
- More task organisation and filtering options.
- Further mobile usability refinements.
- Additional automated test coverage.
- Enhanced task scheduling and reminders.

---

## Development Team

**Team Jinmaveli**

Developed as part of the African Technology Forum (ATF) Team Warmup Challenge.

### Technical Team and Responsibilities

**1. U. Nicholas — Technical Lead / Backend and Deployment**

- Established and managed the Django backend foundation.
- Implemented user authentication and access protection.
- Configured PostgreSQL and environment variables.
- Integrated application components.
- Managed production configuration and deployment on Render.
- Coordinated technical integration and deployment activities.

**2. O. Viona — Frontend Developer / UI and UX**

- Worked on frontend interface development.
- Developed and improved authentication interfaces.
- Worked on dashboard and task-management interfaces.
- Contributed to forms, user feedback, and responsive design improvements.

**3. J. Mary — Database and Application Logic Developer**

- Worked on database models and migrations.
- Implemented task list management functionality.
- Implemented task creation, editing, deletion, and completion logic.
- Worked on task status tracking.
- Contributed to data ownership and user isolation.

### Other Team Members

**4. N. Elizabeth**

**5. A. Jubril**

All five members contributed to the Team Jinmaveli project and its development journey.

---

## License

No separate open-source license has been specified for this repository.
