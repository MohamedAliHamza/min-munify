from django.urls import path

from .import views


urlpatterns = [
    path('nodes/', views.NodeCreateView.as_view(), name='node-create'),
    path('connect-nodes/', views.ConnectNodesView.as_view(), name='connect-nodes'),
    path('find-path/', views.FindPathView.as_view(), name='find-path'),
    path('get-slow-path-result/', views.GetSlowPathResultView.as_view(), name='get-slow-path-result'),
]
