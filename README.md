# GapGo
### Make the Most of Your Free Time

GapGo is a web-based application designed to help students find suitable places to spend their free time between classes. Students enter how much free time they have and what they want to do, and the system suggests places that fit.

The system aims to help students use short breaks well, without wasting time deciding where to go or whether they can get back to class on time.

## Project Information

| Details | Description |
|---|---|
| Project Name | GapGo: Make the Most of Your Free Time |
| Project Type | Web-Based Application |
| Backend | Python Django |
| Frontend | Django Templates, HTML, CSS |
| Database | Supabase PostgreSQL |
| User Roles | Student and Admin |
| Development Status | Ongoing |

## Core Features

### 1. Account Management
- User registration with input validation.
- User login and logout.
- Role-based dashboards for Students and Admins.
- User profile viewing and editing, including a profile photo.

### 2. Free-Time Planner
- Add a free time gap with a date, start time, number of minutes, and activity (Study, Eat, Relax, or Socialize).
- Validation rules: 15 to 480 minutes, must end before midnight, must not overlap another entry, and must not already be over.
- View, edit, and delete your own free time entries.
- Mark a free time as Done or Cancelled.

### 3. Place Recommendations
- Show the places that fit a free time based on the chosen activity.
- A place is suggested only if the student can walk there, stay at least its minimum stay, walk back, and the place is open on arrival.
- Display walking time, time at the place, price range, and opening hours.
- Choose a place for a free time and open it in Google Maps.

### 4. Place Management
- Admins add, edit, and delete places.
- All users can browse and search places by name, address, or activity.
- Admins can view all students' free time entries (read-only).

### 5. Favorites
- Students save and remove places.
- View all saved places on one page.

### 6. Reviews and Ratings
- Students rate a place from 1 to 5 and add an optional comment after marking a free time there as done.
- One review per student per place, which can be edited or deleted.
- Average ratings are shown on the places list and place pages.
- Admins can delete inappropriate reviews.

### 7. Place Reports
- Students report wrong place information (address, hours, walking time, closed, or other).
- Admins review reports and mark them as Resolved or Dismissed with a note.
- Students see the admin's reply under their reports.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Django | Backend web framework |
| Django Templates | Frontend rendering |
| HTML5 | Page structure |
| CSS3 | User interface styling |
| Supabase PostgreSQL | Database management |
| Pillow | Profile photo uploads |
| python-dotenv | Loading environment variables |
| Git and GitHub | Version control and collaboration |

## Database Models

- **User** - Stores account information, role (Student or Admin), contact number, and profile photo.
- **Category** - Stores the activity types: Study, Eat, Relax, and Socialize.
- **Place** - Stores place listings with walking time, minimum stay, opening hours, price range, and location.
- **FreeTimeEntry** - Stores a student's free time, activity, status, and chosen place.
- **Favorite** - Stores the places a student saved.
- **Review** - Stores a student's rating and comment for a place.
- **PlaceReport** - Stores reports about incorrect place information and how the admin handled them.

The sample places added by the `seed_sample_places` command are test data only. They should not be treated as verified real locations.

## Project Setup

### Prerequisites

Make sure the following are installed:

- Python
- Git
- Visual Studio Code or another code editor
- Access to the GapGo Supabase PostgreSQL database

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-GITHUB-USERNAME/GapGo-Matiga-Gian-G8.git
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

Use `.env.example` as your reference and provide the required database credentials and configuration values.

**Important:** Use your own authorized Supabase database credentials. Never upload your actual `.env` file or expose passwords and secret keys on GitHub.

### 5. Apply Database Migrations

```bash
python manage.py migrate
```

This also adds the four default activity categories.

### 6. Create an Administrator Account

```bash
python manage.py createsuperuser
```

Follow the prompts to create the account. Superusers are Admins automatically. Students create their own accounts on the sign-up page.

### 7. Add Sample Places (Optional)

```bash
python manage.py seed_sample_places
```

This adds a few test places so recommendations can be tried right away.

### 8. Run the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

## Git Branching Workflow

The project follows a feature-based Git workflow.

| Branch | Purpose |
|---|---|
| `main` | Stable and released version |
| `develop` | Integration branch for completed features |
| `feature/<feature-name>` | Development branch for individual features |

### Development Workflow

1. Create a feature branch from `develop`.
2. Implement and test the feature.
3. Commit and push the changes.
4. Create a Pull Request into `develop`.
5. Merge the Pull Request after reviewing and testing.
6. When the project increment is ready, create a Pull Request from `develop` into `main`.

### Feature Branches in This Increment

- `feature/place-management`
- `feature/free-time-planner`
- `feature/favorites`
- `feature/reviews`
- `feature/place-reports`
- `feature/readme-and-security`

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
├── templates/
│   ├── accounts/
│   ├── places/
│   ├── planner/
│   ├── favorites/
│   ├── reviews/
│   └── reports/
├── static/
│   └── css/
├── docs/
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Project Documentation

Project reports and supporting documentation are stored in the `docs/` directory.

## Security Notes

- Keep `.env` out of version control.
- Do not upload database passwords or secret keys.
- Keep `.venv/`, `venv/`, `__pycache__/`, and `media/` out of the repository.
- Passwords are hashed by Django and are never stored in plain text.
- Use `.env.example` to document required environment variables without exposing their actual values.

## Developer

**Matiga, Gian A.**

Section: G8

## Repository

[GapGo GitHub Repository](https://github.com/YOUR-GITHUB-USERNAME/GapGo-Matiga-Gian-G8)