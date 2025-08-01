from rest_framework import serializers

from apps.nodes.models import Node, Edge


class NodeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Node
        fields = ['id', 'name']

class ConnectNodesSerializer(serializers.ModelSerializer):
    from_node = serializers.SlugRelatedField(queryset=Node.objects.all(), slug_field="name")
    to_node = serializers.SlugRelatedField(queryset=Node.objects.all(), slug_field="name")

    class Meta:
        model = Edge
        fields = ["from_node", "to_node"]

    def validate(self, data):
        if data["from_node"] == data["to_node"]:
            raise serializers.ValidationError("Cannot connect a node to itself.")
        return data

class FindPathRequestSerializer(serializers.Serializer):
    FromNode = serializers.CharField()
    ToNode = serializers.CharField()


class GetTaskResultSerializer(serializers.Serializer):
    task_id = serializers.CharField()
