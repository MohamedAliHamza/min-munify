import pytest
from unittest.mock import patch, MagicMock
from django.urls import reverse
from rest_framework import status


@pytest.mark.django_db
class TestGetSlowPathResultApi:
    
    @staticmethod
    def get_url(task_id: str = "test-task-id"):
        return reverse("get-slow-path-result") + f"?task_id={task_id}"


    @patch("apps.nodes.api.views.AsyncResult")
    def test_get_result_pending(self, mock_async_result, client):
        mock_result = MagicMock()
        mock_result.status = "PENDING"
        mock_result.result = None
        mock_async_result.return_value = mock_result

        response = client.get(self.get_url())

        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert response.json() == {
            "status": "UNKNOWN",
            "message": "Task ID not found"
        }

    @patch("apps.nodes.api.views.AsyncResult")
    def test_get_result_ready_success(self, mock_async_result, client):
        mock_result = MagicMock()
        mock_result.status = "SUCCESS"
        mock_result.result = ["A", "B", "C"]
        mock_result.ready.return_value = True
        mock_result.successful.return_value = True
        mock_async_result.return_value = mock_result

        response = client.get(self.get_url())


        assert response.status_code == status.HTTP_200_OK
        assert response.json() == {
            "status": "SUCCESS",
            "result": ["A", "B", "C"]
        }

    @patch("apps.nodes.api.views.AsyncResult")
    def test_get_result_failed(self, mock_async_result, client):
        mock_result = MagicMock()
        mock_result.status = "FAILURE"
        mock_result.ready.return_value = True
        mock_result.successful.return_value = False
        mock_result.result = Exception("Something went wrong")
        mock_async_result.return_value = mock_result

        response = client.get(self.get_url())

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.json() == {
            "status": "FAILURE",
            "error": "Something went wrong"
        }

    @patch("apps.nodes.api.views.AsyncResult")
    def test_get_result_running(self, mock_async_result, client):
        mock_result = MagicMock()
        mock_result.status = "STARTED"
        mock_result.ready.return_value = False
        mock_result.successful.return_value = None
        mock_async_result.return_value = mock_result

        response = client.get(self.get_url())

        assert response.status_code == status.HTTP_200_OK
        assert response.json() == {
            "status": "STARTED"
        }
