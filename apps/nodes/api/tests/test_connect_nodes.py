# tests/test_connect_nodes.py

import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from apps.nodes.models import Node, Edge


@pytest.mark.django_db
class TestConnectNodes:
    
    @staticmethod
    def get_url():
        return reverse("connect-nodes")

    @pytest.fixture
    def node_a(self):
        return Node.objects.create(name="A")

    @pytest.fixture
    def node_b(self):
        return Node.objects.create(name="B")

    def test_create_edge_success(self, client, node_a, node_b):
        response = client.post(self.get_url(), {"from_node": "A", "to_node": "B"}, format="json")

        assert response.status_code == status.HTTP_201_CREATED
        assert Edge.objects.filter(from_node=node_a, to_node=node_b).exists()

    def test_duplicate_edge_not_allowed(self, client, node_a, node_b):
        Edge.objects.create(from_node=node_a, to_node=node_b)
        response = client.post(self.get_url(), {"from_node": "A", "to_node": "B"}, format="json")

        assert response.status_code == status.HTTP_400_BAD_REQUEST

    def test_self_connection_not_allowed(self, client, node_a):
        response = client.post(self.get_url(), {"from_node": "A", "to_node": "A"}, format="json")

        assert response.status_code == status.HTTP_400_BAD_REQUEST
