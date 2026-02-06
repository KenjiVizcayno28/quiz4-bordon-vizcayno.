from django.urls import path
from . import views

urlpatterns = [
    path('', views.getRoutes, name='routes'),
    path('api/v1/projects', views.getProjects, name='projects'),
    path('api/v1/projects/<id>', views.getProject, name='project'),
]