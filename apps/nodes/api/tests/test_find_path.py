import pytest
from unittest.mock import patch
from django.urls import reverse
from rest_framework import status


@pytest.mark.django_db
class TestFindPathApi:
    @staticmethod
    def get_url():
        return reverse("find-path")

    def test_find_path_success(self, client):
        with patch('apps.nodes.api.tasks.find_path_task.delay') as mock_task:
            mock_task.return_value.id = "mock-task-id"

            response = client.post(self.get_url(), {"FromNode": "A", "ToNode": "B"})
            assert response.status_code == status.HTTP_200_OK
            assert response.json() == {"task_id": "mock-task-id"}
