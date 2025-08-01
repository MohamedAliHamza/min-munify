from drf_spectacular.utils import extend_schema, OpenApiResponse, OpenApiParameter
from rest_framework.generics import CreateAPIView
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status

from .serializers import NodeSerializer, FindPathRequestSerializer, ConnectNodesSerializer
from .tasks import find_path_task
from apps.nodes.models import Node, Edge
from config.celery import app
from celery.result import AsyncResult


class NodeCreateView(CreateAPIView):
    serializer_class = NodeSerializer
    queryset = Node.objects.all()

    @extend_schema(
        request=NodeSerializer,
        responses={201: NodeSerializer},
        description="Create a new Node object.",
        summary="Create Node",
        tags=["Nodes"],
    )
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)


class ConnectNodesView(CreateAPIView):
    serializer_class = ConnectNodesSerializer
    queryset = Edge.objects.all()
    
    @extend_schema(
        request=ConnectNodesSerializer,
        responses={201: ConnectNodesSerializer},
        description="Create edge between two nodes.",
        summary="Create Edge - Connect Nodes",
        tags=["Nodes"],
    )
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)


class FindPathView(APIView):
    @extend_schema(
        request=FindPathRequestSerializer,
        responses={
            200: OpenApiResponse(description="", response={"task_id": "123"}),
        },
        description="Find a path between two nodes by their names.",
        summary="Find Path",
        tags=["Nodes"],
    )
    def post(self, request):
        serializer = FindPathRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        from_node = serializer.validated_data['FromNode']
        to_node = serializer.validated_data['ToNode']
        
        task = find_path_task.delay(from_node, to_node)

        return Response({"task_id": task.id}, status=status.HTTP_200_OK)


class GetSlowPathResultView(APIView):

    @extend_schema(
        parameters=[
            OpenApiParameter(name='task_id', required=True, location=OpenApiParameter.QUERY, description='Celery Task ID')
        ],
        responses={200: dict},
        description="Get the result of a slow path finding task.",
        summary="Get Slow Path Result",
        tags=["Nodes"],
    )
    def get(self, request):
        task_id = request.query_params.get("task_id")
        result = AsyncResult(task_id, app=app)

        if result.status == "PENDING" and result.result is None:
            return Response({
                "status": "UNKNOWN",
                "message": "Task ID not found"
            }, status=status.HTTP_404_NOT_FOUND)

        if result.ready():
            if result.successful():
                return Response({
                    "status": result.status,
                    "result": result.result
                }, status=status.HTTP_200_OK)
            else:
                return Response({
                    "status": result.status,
                    "error": str(result.result)
                }, status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response({
                "status": result.status
            }, status=status.HTTP_200_OK)
