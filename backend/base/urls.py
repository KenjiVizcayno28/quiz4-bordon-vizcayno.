from django.urls import path
from . import views

urlpatterns = [
    path('', views.getRoutes, name='routes'),
    path('api/v1/projects/', views.getProjects, name='projects'),
    path('api/v1/projects/<id>', views.getProject, name='project'),
    path('api/v1/projects/create/', views.ProjectCreate, name='create-project'),
    path('api/v1/projects/<id>/task/create/', views.TaskCreate, name='create-task' ),
    path('users/login/', views.MyTokenObtainPairView.as_view(), name='token_obtain_pair'),
]