from django.db import models


class Node(models.Model):
    name = models.CharField(max_length=255, unique=True)
    
    def __str__(self):
        return self.name


class Edge(models.Model):
    from_node = models.ForeignKey(Node, related_name="outgoing_edges", on_delete=models.CASCADE)
    to_node = models.ForeignKey(Node, related_name="incoming_edges", on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.from_node.name} -> {self.to_node.name}"

    class Meta:
        unique_together = ('from_node', 'to_node')
