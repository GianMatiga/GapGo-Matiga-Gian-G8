# GapGo: Make the Most of Your Free Time

GapGo helps students find a good place to spend a gap between classes. A student enters how much free time they have and what they want to do (study, eat, relax, or socialize), and GapGo suggests places they can walk to, enjoy, and get back from in time.

Built with Django (templates for the frontend) and PostgreSQL / Supabase.

## Features

**Phase 1 – Account Feature**
- Registration with validation, login, logout
- Role-based dashboards (Student and Admin)
- Profile view and edit (own profile only)

**Phase 2 – Core Feature: Free-Time Planner with Place Recommendations**

| Who | What they can do |
|---|---|
| Student | Add, view, edit, and delete their own free time entries (date, start time, minutes free, activity, notes) |
| Student | See recommended places for each entry and choose one |
| Student | Mark an entry as done or cancelled; browse and search places |
| Admin | Add, edit, and delete places (category, walking time, minimum stay, opening hours, price, map location) |
| Admin | View all students' free time entries (read-only) |

How recommendations work: a place is suggested when it matches the chosen activity, is active, the student can walk there, stay at least the place's minimum stay, and walk back within their free time, and the place is open when they arrive.

Validation rules include: free time of 15 to 480 minutes, must end before midnight, must not already be over, must not overlap another of the student's entries, and opening hours must be complete and in order.

**Extra feature: Favorites**
- Students save places with one click (Save / Saved) from the places list or a place page, and see them on `/favorites/`
- Saved places are linked to the student (one save per place), and removing a save is one click
- The student dashboard shows how many places they saved; the admin dashboard shows the most saved places

**Extra feature: Reviews and ratings**
- After a student marks a free time at a place as done, they can rate the place from 1 to 5 and add a short comment
- One review per student per place; students can edit or delete their own review at `/reviews/`
- Place pages and lists show the average rating; admins can delete any review to remove inappropriate content
- The student dashboard shows how many reviews they wrote; the admin dashboard shows the latest reviews

**Extra feature: Report incorrect place information**
- Students tap Report a problem on a place (wrong address, hours, walking time, closed, or other) and describe it
- A student cannot send the same open report twice for one place, and can edit or delete a report until the admin handles it
- Admins review reports at `/reports/manage/`, mark them resolved or dismissed with a note (a note is required when dismissing), and can jump to the place to fix it
- Students see the admin's reply under My reports; dashboards show report counts

### Data model
- `User` (accounts) 1 – N `FreeTimeEntry` (planner)
- `Category` (places) 1 – N `Place` (places)
- `Category` 1 – N `FreeTimeEntry`
- `Place` 1 – N `FreeTimeEntry` (chosen place)
- `User` 1 – N `Place` (admin who added it)
- `User` 1 – N `Favorite` – N 1 `Place` (a student saving a place)
- `User` 1 – N `Review` – N 1 `Place` (a student rating a place)
- `User` 1 – N `PlaceReport` – N 1 `Place` (a student reporting a problem; the admin who handled it is also a `User`)

## Setup

1. Clone the repo and open the folder.
2. Create and activate a virtual environment:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```
3. Install packages: `pip install -r requirements.txt`
4. Create a `.env` file next to `manage.py` (see `.env.example`) with your Supabase / PostgreSQL details. Never commit this file.
5. Create the tables: `python manage.py migrate`
   (This also adds the four activity categories.)
6. Create an admin account: `python manage.py createsuperuser`
7. Optional sample places for testing: `python manage.py seed_sample_places`
8. Run the server: `python manage.py runserver`

Students sign up at `/register/`. Admins are created with `createsuperuser`.

## Main pages

| URL | Who |
|---|---|
| `/free-time/` | Student: my free time |
| `/free-time/new/` | Student: add free time |
| `/free-time/<id>/` | Student: details and recommended places |
| `/free-time/all/` | Admin: all students' free time |
| `/places/` | Everyone logged in: browse and search places |
| `/places/new/` | Admin: add a place |
| `/favorites/` | Student: saved places |
| `/reviews/` | Student: my reviews |
| `/reports/` | Student: my reports |
| `/reports/manage/` | Admin: review reports |

## Git workflow
- `main`: stable code only
- `develop`: integration branch
- `feature/<name>`: one branch per feature, merged into `develop` with a Pull Request
