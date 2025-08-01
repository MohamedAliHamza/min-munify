import pytest
from rest_framework import status
from django.urls import reverse

from apps.nodes.models import Node


@pytest.mark.django_db
class TestCreateNodeAPI:

    @staticmethod
    def get_url():
        return reverse("node-create")

    def test_create_node_success(self, client):
        payload = {"name": "A"}
        response = client.post(self.get_url(), payload)

        assert response.status_code == status.HTTP_201_CREATED
        assert Node.objects.count() == 1
        assert Node.objects.first().name == "A"

    def test_create_node_duplicate_name(self, client):
        Node.objects.create(name="B")
        payload = {"name": "B"}
        response = client.post(self.get_url(), payload)

        assert response.status_code == status.HTTP_400_BAD_REQUEST
