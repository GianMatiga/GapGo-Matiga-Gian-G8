# GapGo
### Make the Most of Your Free Time

GapGo is a web-based application designed to help students make better use of their free time between classes. Students can enter their available time and preferred activity, then receive place recommendations that fit their schedule.

The system helps students discover suitable places, organize their free-time activities, and make informed decisions based on walking time, minimum stay, opening hours, and price range.

## Live Application

**Deployment Link:**  
https://gapgo-matiga-gian-g8.onrender.com/

**GitHub Repository:**  
https://github.com/GianMatiga/GapGo-Matiga-Gian-G8

## Project Information

| Details | Description |
|---|---|
| Project Name | GapGo: Make the Most of Your Free Time |
| Project Type | Web-Based Application |
| Backend | Python Django |
| Frontend | Django Templates, HTML, CSS |
| Database | Supabase PostgreSQL |
| Hosting | Render |
| User Roles | Student and Administrator |
| Development Status | Completed and Deployed |

## Test Accounts

The following accounts are provided for application evaluation.

| Role | Username | Test Password |
|---|---|---|
| Student | [Enter student test username] | [Enter student test password] |
| Administrator | [Enter administrator test username] | [Enter administrator test password] |

**Note:** These credentials are intended for testing and evaluation only. Do not include personal account passwords, production secrets, or database credentials.

## Core Features

### 1. Account Management
- Student account registration.
- User login and logout.
- Role-based access for Students and Administrators.
- Profile viewing and editing, including contact number and profile photo.

### 2. Place Directory
- Browse available places.
- Discover places by activity category.
- View place descriptions, addresses, walking time, minimum stay, opening hours, and price range.
- View detailed information about each place.

### 3. Free-Time Planner
- Create free-time entries with a date, start time, duration, and activity category.
- Add optional notes and select a place.
- View, edit, and manage personal free-time entries.
- Mark entries as Planned, Done, or Cancelled.
- Prevent invalid durations, entries extending past midnight, and overlapping non-cancelled entries.

### 4. Time-Based Recommendations
- Recommend places that match the selected activity category.
- Check whether the available time is sufficient for the walking time and minimum stay.
- Consider stored opening-hour information.
- Display relevant place information to help students choose a suitable destination.

### 5. Favorites
- Save places as favorites.
- View saved places.
- Remove places from favorites.
- Prevent duplicate favorites for the same user and place.

### 6. Reviews and Ratings
- Submit a rating from 1 to 5 for a place.
- Add an optional comment.
- Edit or update an existing review.
- Allow only one review per student for each place.

### 7. Place Reports
- Submit reports about incorrect place information.
- Select an issue type: Address, Hours, Walking Time, Closed, or Other.
- Provide a description of the reported issue.
- Administrators can review reports, update their status, and add an administrative note.
- Record the administrator who handles a report.

### 8. Place Management
- Administrators can create, update, and delete place records.
- Administrators can manage place information and active status.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Django | Backend web framework |
| Django Templates | Frontend rendering |
| HTML5 | Web page structure |
| CSS3 | User interface styling |
| Supabase PostgreSQL | Database management |
| Pillow | Profile photo processing |
| python-dotenv | Environment variable management |
| Gunicorn | Production application server |
| WhiteNoise | Static file serving |
| Render | Application hosting |
| Git and GitHub | Version control and repository hosting |

## Database Models

GapGo uses the following Django models:

- **User** – Stores account information, role, contact number, and profile photo.
- **Category** – Stores activity categories such as Study, Eat, Relax, and Socialize.
- **Place** – Stores place information, including category, address, walking time, minimum stay, opening hours, and price range.
- **FreeTimeEntry** – Stores a student's free-time schedule, selected activity, status, and optional selected place.
- **Favorite** – Stores places saved by students.
- **Review** – Stores student ratings and optional comments for places.
- **PlaceReport** – Stores reports about incorrect place information and their administrative handling details.

## Project Setup

### Prerequisites

Make sure the following are installed:

- Python
- Git
- Visual Studio Code or another code editor
- Access to the GapGo Supabase PostgreSQL database

### 1. Clone the Repository

```bash
git clone https://github.com/GianMatiga/GapGo-Matiga-Gian-G8.git
```

Navigate into the project directory:

```bash
cd GapGo-Matiga-Gian-G8
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Or on Windows Command Prompt:

```bat
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Use `.env.example` as a reference and provide the required database credentials and application configuration values.

**Important:** Use your own authorized Supabase database credentials. Never upload your actual `.env` file or expose passwords and secret keys on GitHub.

### 5. Apply Database Migrations

```bash
python manage.py migrate
```

This applies the database migrations and creates the required database tables.

### 6. Create an Administrator Account

```bash
python manage.py createsuperuser
```

Follow the prompts to create the administrator account. Superusers are automatically assigned the Administrator role.

Students can create their own accounts through the registration page.

### 7. Add Sample Places (Optional)

```bash
python manage.py seed_sample_places
```

This command adds sample place records for testing the application's place directory and recommendation features.

**Note:** Sample places are test data and should not be treated as verified real-world locations.

### 8. Run the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

## Running Automated Tests

GapGo includes automated tests for core application behavior, including free-time validation, access control, and planner operations.

Make sure your virtual environment is activated and your database environment variables are configured.

### Run the Full Test Suite

```bash
python manage.py test --keepdb
```

The project test suite includes 17 tests covering:

- Valid free-time form submissions.
- Invalid duration and past free-time rejection.
- Overlapping free-time rejection.
- Login requirements.
- Student free-time creation.
- Protection against viewing, editing, or deleting another student's entries.
- Administrator access restrictions.
- Updating and deleting personal entries.
- Updating free-time entry status.

### Run Django System Checks

```bash
python manage.py check
```

### Check Python Package Dependencies

```bash
pip check
```

## Deployment

GapGo is deployed publicly using Render and uses Supabase PostgreSQL as its production database.

**Live Application:**  
https://gapgo-matiga-gian-g8.onrender.com/

### Deployment Steps

#### 1. Prepare the Django Application
- Configure Django for production.
- Add Gunicorn as the production application server.
- Configure WhiteNoise for static file serving.
- Configure production static file settings.
- Prepare the `build.sh` script for dependency installation, static file collection, and database migrations.

#### 2. Push the Project to GitHub
- Push the completed deployment configuration to the project's `main` branch.
- Ensure the repository contains the required deployment files.

#### 3. Create a Render Web Service
- Connect the GitHub repository: `GianMatiga/GapGo-Matiga-Gian-G8`.
- Select the `main` branch.
- Choose Python as the runtime.
- Select the Free instance.
- Leave the Root Directory blank.

#### 4. Configure Build and Start Commands

**Build Command:**

```bash
./build.sh
```

**Start Command:**

```bash
gunicorn config.wsgi:application
```

#### 5. Configure Environment Variables
- Add the Supabase PostgreSQL connection details.
- Configure the Django secret key.
- Set `DEBUG=False`.
- Configure the allowed host:
  `gapgo-matiga-gian-g8.onrender.com`
- Configure the trusted CSRF origin:
  `https://gapgo-matiga-gian-g8.onrender.com`
- Enable the required production security settings.

#### 6. Deploy the Application
- Start the deployment through Render.
- Allow the build process to install dependencies, collect static files, and apply database migrations.
- Check the deployment logs for errors.

#### 7. Verify the Deployed Application
- Open the public deployment link.
- Check page loading and static files.
- Test student registration and login.
- Verify database connectivity.
- Test Student and Administrator features.

### Deployment Configuration

| Component | Configuration |
|---|---|
| Hosting Platform | Render |
| Repository | GitHub |
| Deployment Branch | `main` |
| Runtime | Python |
| Instance Type | Free |
| Build Command | `./build.sh` |
| Start Command | `gunicorn config.wsgi:application` |
| Database | Supabase PostgreSQL |
| Static File Handling | WhiteNoise |
| Production Debug Mode | `False` |

## Repository Structure

```text
GapGo-Matiga-Gian-G8/
│
├── accounts/
├── places/
├── planner/
├── favorites/
├── reviews/
├── reports/
├── config/
│
├── templates/
│   ├── accounts/
│   ├── places/
│   ├── planner/
│   ├── favorites/
│   ├── reviews/
│   ├── reports/
│   ├── 404.html
│   └── 500.html
│
├── static/
│   └── css/
│
├── docs/
│   ├── GapGo-Matiga-Gian-G8-PD2.pdf
│   ├── GapGo-Matiga-Gian-G8-PD3.pdf
│   └── GapGo-Matiga-Gian-G8-SDD.pdf
│
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Project Documentation

Project documentation is stored in the `docs/` directory.

| Document | Description |
|---|---|
| GapGo-Matiga-Gian-G8-PD2.pdf | Project Development 2 documentation |
| GapGo-Matiga-Gian-G8-PD3.pdf | Project Development 3 documentation |
| GapGo-Matiga-Gian-G8-SDD.pdf | Final Software Design Document |

## Security Notes

- Keep `.env` out of version control.
- Never upload database passwords or secret keys.
- Keep `.venv/`, `venv/`, `__pycache__/`, and unnecessary uploaded media out of the repository.
- Django handles password hashing; passwords are not stored in plain text.
- Use `.env.example` to document required environment variables without exposing actual values.
- Keep `DEBUG=False` in production.
- Custom 404 and 500 error pages are provided for production error handling.
- Use authorized database credentials when configuring the application.

## Developer

**Matiga, Gian A.**

BS Information Technology

**Section:** G8

**Course:** CSIT 327 – Information Management 2

**Instructor:** Frederick L. Revilleza Jr.

## Links

- **Live Application:** https://gapgo-matiga-gian-g8.onrender.com/
- **GitHub Repository:** https://github.com/GianMatiga/GapGo-Matiga-Gian-G8