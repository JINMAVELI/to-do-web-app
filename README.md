# TaskFlow — ATF Team Warmup

TaskFlow is a to-do list web application with user accounts, built by **TEAM_JINMAVELI** as the ATF AI Challenge team warmup exercise. Each user creates their own lists and tasks, and only ever sees their own data.

**Live app:** https://to-do-web-app-7iqe.onrender.com

## What we built
- **Accounts:** sign up, log in and log out, with sessions that persist after refreshing the page. Signed-out visitors are sent to the login page and cannot see any list data.
- **Lists:** create, rename and delete lists, with a confirmation step before deletion. Each list shows how many tasks are still open.
- **Tasks:** add tasks to a list, edit their text, mark them done and not done again, and delete them. Done tasks are styled differently from open ones.
- **Ownership checks:** every list and task view verifies that the signed-in user owns the data, so nobody can read or change another user's lists or tasks, even by editing the URL.
- **Server-side storage:** all data is stored in PostgreSQL on the server, so the same lists appear from another device or browser.

## Stack
- **Backend:** Python and Django
- **Database:** Neon PostgreSQL
- **Frontend:** Django templates with responsive styling
- **Hosting:** Render web service, with the production database on Neon PostgreSQL, separate from Render
- **Tests:** Django unit tests covering authentication and the List/Task CRUD views, including ownership checks

## Team
- **Nick** — Django project foundation, authentication, deployment
- **Viona** — frontend templates and responsive styling
- **María** — List and Task models, forms, CRUD views with ownership checks, URLs, initial migration and unit tests

## Local setup

```bash
git clone [https://github.com/JINMAVELI/to-do-web-app.git](https://github.com/JINMAVELI/to-do-web-app.git)
cd to-do-web-app
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file with the settings the project expects, for example:

```env
SECRET_KEY=your-local-secret-key
DEBUG=True
DATABASE_URL=postgres://user:password@localhost:5432/taskflow
```

Then run the migrations and start the development server:

```bash
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/` and create an account to try it.

Run the tests with:

```bash
python manage.py test
```

## Hosting notes
The app is deployed on Render's free tier. The service sleeps after a period without visits, so the first request can take under a minute while it wakes up. The production database is Neon PostgreSQL, separate from Render, so Render's free PostgreSQL expiry does not apply to our data. Secrets are provided through environment variables and are not committed to this repository.

## Known issues
- Free-tier hosting can be slow to wake after inactivity.
- Authentication and email configuration were still being verified in the team's final live test pass before submission.

## Submission
Built for the ATF AI Challenge team warmup exercise. A disposable test account with one completed and one open task is shared privately with ATF through the submission form, not in this repository.
