
from datetime import date, time, timedelta

from django.test import TestCase
from django.urls import reverse

from accounts.models import User
from places.models import Category
from planner.forms import FreeTimeEntryForm
from planner.models import FreeTimeEntry


class PlannerTests(TestCase):
    def setUp(self):
        self.student = User.objects.create_user(
            username="student1",
            email="student1@example.com",
            password="TestPassword123!",
            role=User.Role.STUDENT,
        )

        self.other_student = User.objects.create_user(
            username="student2",
            email="student2@example.com",
            password="TestPassword123!",
            role=User.Role.STUDENT,
        )

        self.admin = User.objects.create_user(
            username="admin1",
            email="admin1@example.com",
            password="TestPassword123!",
            role=User.Role.ADMIN,
        )

        self.category, created = Category.objects.get_or_create(
            name="PD3 Test Study",
            defaults={
                "description": "Study activities for testing",
            },
        )

        self.entry = FreeTimeEntry.objects.create(
            user=self.student,
            date=date.today() + timedelta(days=1),
            start_time=time(10, 0),
            duration_minutes=60,
            category=self.category,
        )

    def test_valid_free_time_form(self):
        form = FreeTimeEntryForm(data={
            "date": (date.today() + timedelta(days=2)).isoformat(),
            "start_time": "10:00",
            "duration_minutes": 60,
            "category": self.category.pk,
            "notes": "Study session",
        })

        self.assertTrue(form.is_valid())

    def test_invalid_duration_is_rejected(self):
        form = FreeTimeEntryForm(data={
            "date": (date.today() + timedelta(days=2)).isoformat(),
            "start_time": "10:00",
            "duration_minutes": 10,
            "category": self.category.pk,
            "notes": "",
        })

        self.assertFalse(form.is_valid())
        self.assertIn("duration_minutes", form.errors)

    def test_past_free_time_is_rejected(self):
        form = FreeTimeEntryForm(data={
            "date": (date.today() - timedelta(days=1)).isoformat(),
            "start_time": "10:00",
            "duration_minutes": 60,
            "category": self.category.pk,
            "notes": "",
        })

        self.assertFalse(form.is_valid())
        self.assertIn("date", form.errors)

    def test_overlapping_free_time_is_rejected(self):
        form = FreeTimeEntryForm(
            data={
                "date": self.entry.date.isoformat(),
                "start_time": "10:30",
                "duration_minutes": 60,
                "category": self.category.pk,
                "notes": "",
            },
            instance=FreeTimeEntry(user=self.student),
        )

        self.assertFalse(form.is_valid())
        self.assertIn("start_time", form.errors)

    def test_login_required_for_entry_list(self):
        response = self.client.get(reverse("planner:list"))

        self.assertEqual(response.status_code, 302)

    def test_student_can_create_free_time(self):
        self.client.login(
            username="student1",
            password="TestPassword123!",
        )

        response = self.client.post(
            reverse("planner:create"),
            {
                "date": (date.today() + timedelta(days=2)).isoformat(),
                "start_time": "13:00",
                "duration_minutes": 60,
                "category": self.category.pk,
                "notes": "Review session",
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(
            FreeTimeEntry.objects.filter(user=self.student).count(),
            2,
        )

    def test_student_cannot_view_another_students_entry(self):
        other_entry = FreeTimeEntry.objects.create(
            user=self.other_student,
            date=date.today() + timedelta(days=2),
            start_time=time(13, 0),
            duration_minutes=60,
            category=self.category,
        )

        self.client.login(
            username="student1",
            password="TestPassword123!",
        )

        response = self.client.get(
            reverse("planner:detail", args=[other_entry.pk])
        )

        self.assertEqual(response.status_code, 404)

    def test_student_cannot_update_another_students_entry(self):
        other_entry = FreeTimeEntry.objects.create(
            user=self.other_student,
            date=date.today() + timedelta(days=2),
            start_time=time(13, 0),
            duration_minutes=60,
            category=self.category,
        )

        self.client.login(
            username="student1",
            password="TestPassword123!",
        )

        response = self.client.post(
            reverse("planner:update", args=[other_entry.pk]),
            {
                "date": (date.today() + timedelta(days=3)).isoformat(),
                "start_time": "14:00",
                "duration_minutes": 60,
                "category": self.category.pk,
                "notes": "Unauthorized update",
            },
        )

        self.assertEqual(response.status_code, 404)

    def test_student_cannot_delete_another_students_entry(self):
        other_entry = FreeTimeEntry.objects.create(
            user=self.other_student,
            date=date.today() + timedelta(days=2),
            start_time=time(13, 0),
            duration_minutes=60,
            category=self.category,
        )

        self.client.login(
            username="student1",
            password="TestPassword123!",
        )

        response = self.client.post(
            reverse("planner:delete", args=[other_entry.pk])
        )

        self.assertEqual(response.status_code, 404)
        self.assertTrue(
            FreeTimeEntry.objects.filter(pk=other_entry.pk).exists()
        )

    def test_unauthenticated_user_cannot_create_entry(self):
        response = self.client.post(
            reverse("planner:create"),
            {},
        )

        self.assertEqual(response.status_code, 302)

    def test_unauthenticated_user_cannot_update_entry(self):
        response = self.client.post(
            reverse("planner:update", args=[self.entry.pk]),
            {},
        )

        self.assertEqual(response.status_code, 302)

    def test_unauthenticated_user_cannot_delete_entry(self):
        response = self.client.post(
            reverse("planner:delete", args=[self.entry.pk])
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            FreeTimeEntry.objects.filter(pk=self.entry.pk).exists()
        )

    def test_student_cannot_access_admin_entry_list(self):
        self.client.login(
            username="student1",
            password="TestPassword123!",
        )

        response = self.client.get(reverse("planner:admin_list"))

        self.assertRedirects(
            response,
            reverse("accounts:student_dashboard"),
            fetch_redirect_response=False,
        )

    def test_admin_can_access_admin_entry_list(self):
        self.client.login(
            username="admin1",
            password="TestPassword123!",
        )

        response = self.client.get(reverse("planner:admin_list"))

        self.assertEqual(response.status_code, 200)

    def test_student_can_update_own_entry(self):
        self.client.login(
            username="student1",
            password="TestPassword123!",
        )

        new_date = date.today() + timedelta(days=3)

        response = self.client.post(
            reverse("planner:update", args=[self.entry.pk]),
            {
                "date": new_date.isoformat(),
                "start_time": "11:00",
                "duration_minutes": 60,
                "category": self.category.pk,
                "notes": "Updated study session",
            },
        )

        self.entry.refresh_from_db()

        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.entry.date, new_date)

    def test_student_can_delete_own_entry(self):
        self.client.login(
            username="student1",
            password="TestPassword123!",
        )

        response = self.client.post(
            reverse("planner:delete", args=[self.entry.pk])
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(
            FreeTimeEntry.objects.filter(pk=self.entry.pk).exists()
        )

    def test_student_can_mark_entry_as_done(self):
        self.client.login(
            username="student1",
            password="TestPassword123!",
        )

        response = self.client.post(
            reverse("planner:set_status", args=[self.entry.pk]),
            {"status": FreeTimeEntry.Status.DONE},
        )

        self.entry.refresh_from_db()

        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.entry.status, FreeTimeEntry.Status.DONE)
