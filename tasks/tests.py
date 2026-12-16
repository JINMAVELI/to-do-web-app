from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import List, Task

User = get_user_model()


class TaskModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="mary",
            password="testpassword123",
        )
        self.task_list = List.objects.create(
            owner=self.user,
            title="Work",
        )

    def test_completed_at_set_when_done_and_cleared_when_reopened(self):
        task = Task.objects.create(
            list=self.task_list,
            title="Finish CRUD",
            status=Task.STATUS_TODO,
        )
        self.assertIsNone(task.completed_at)

        task.status = Task.STATUS_DONE
        task.save()
        task.refresh_from_db()
        self.assertIsNotNone(task.completed_at)

        task.status = Task.STATUS_TODO
        task.save()
        task.refresh_from_db()
        self.assertIsNone(task.completed_at)


class ListAndTaskCRUDTests(TestCase):
    def setUp(self):
        self.user_a = User.objects.create_user(
            username="user_a",
            password="testpassword123",
        )
        self.user_b = User.objects.create_user(
            username="user_b",
            password="testpassword123",
        )
        self.list_a = List.objects.create(
            owner=self.user_a,
            title="User A List",
        )
        self.list_b = List.objects.create(
            owner=self.user_b,
            title="User B List",
        )
        self.task_a = Task.objects.create(
            list=self.list_a,
            title="User A Task",
        )
        self.task_b = Task.objects.create(
            list=self.list_b,
            title="User B Task",
        )

    def test_unauthenticated_user_is_redirected(self):
        response = self.client.get(reverse("list_list"))
        self.assertEqual(response.status_code, 302)

    def test_create_list_assigns_logged_in_user_as_owner(self):
        self.client.login(username="user_a", password="testpassword123")
        response = self.client.post(
            reverse("list_create"),
            {"title": "New List", "description": "My tasks"},
        )
        self.assertEqual(response.status_code, 302)
        created_list = List.objects.get(title="New List")
        self.assertEqual(created_list.owner, self.user_a)

    def test_user_cannot_access_or_modify_other_users_list(self):
        self.client.login(username="user_a", password="testpassword123")

        detail_response = self.client.get(
            reverse("list_detail", kwargs={"pk": self.list_b.pk})
        )
        self.assertEqual(detail_response.status_code, 404)

        update_response = self.client.post(
            reverse("list_update", kwargs={"pk": self.list_b.pk}),
            {"title": "Hacked", "description": ""},
        )
        self.assertEqual(update_response.status_code, 404)

        delete_response = self.client.post(
            reverse("list_delete", kwargs={"pk": self.list_b.pk})
        )
        self.assertEqual(delete_response.status_code, 404)
        self.assertTrue(List.objects.filter(pk=self.list_b.pk).exists())

    def test_create_task_in_own_list_and_block_other_users_list(self):
        self.client.login(username="user_a", password="testpassword123")

        own_response = self.client.post(
            reverse("task_create", kwargs={"list_pk": self.list_a.pk}),
            {
                "title": "New Task",
                "description": "Details",
                "status": Task.STATUS_TODO,
                "priority": Task.PRIORITY_HIGH,
            },
        )
        self.assertEqual(own_response.status_code, 302)
        self.assertTrue(
            Task.objects.filter(list=self.list_a, title="New Task").exists()
        )

        other_response = self.client.post(
            reverse("task_create", kwargs={"list_pk": self.list_b.pk}),
            {
                "title": "Unauthorized Task",
                "description": "",
                "status": Task.STATUS_TODO,
                "priority": Task.PRIORITY_LOW,
            },
        )
        self.assertEqual(other_response.status_code, 404)

    def test_user_cannot_modify_or_delete_other_users_task(self):
        self.client.login(username="user_a", password="testpassword123")

        update_response = self.client.post(
            reverse("task_update", kwargs={"pk": self.task_b.pk}),
            {
                "title": "Hacked Task",
                "description": "",
                "status": Task.STATUS_DONE,
                "priority": Task.PRIORITY_HIGH,
            },
        )
        self.assertEqual(update_response.status_code, 404)

        delete_response = self.client.post(
            reverse("task_delete", kwargs={"pk": self.task_b.pk})
        )
        self.assertEqual(delete_response.status_code, 404)
        self.assertTrue(Task.objects.filter(pk=self.task_b.pk).exists())

    def test_toggle_complete_requires_post_and_updates_completed_at(self):
        self.client.login(username="user_a", password="testpassword123")
        url = reverse("task_toggle_complete", kwargs={"pk": self.task_a.pk})

        get_response = self.client.get(url)
        self.assertEqual(get_response.status_code, 405)

        post_done = self.client.post(url)
        self.assertEqual(post_done.status_code, 302)
        self.task_a.refresh_from_db()
        self.assertEqual(self.task_a.status, Task.STATUS_DONE)
        self.assertIsNotNone(self.task_a.completed_at)

        post_reopen = self.client.post(url)
        self.assertEqual(post_reopen.status_code, 302)
        self.task_a.refresh_from_db()
        self.assertEqual(self.task_a.status, Task.STATUS_TODO)
        self.assertIsNone(self.task_a.completed_at)

    def test_user_cannot_toggle_other_users_task(self):
        self.client.login(username="user_a", password="testpassword123")
        url = reverse("task_toggle_complete", kwargs={"pk": self.task_b.pk})
        response = self.client.post(url)
        self.assertEqual(response.status_code, 404)
