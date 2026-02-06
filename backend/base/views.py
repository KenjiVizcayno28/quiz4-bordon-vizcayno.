from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import *
from .serializers import *
# Create your views here.
@api_view(['GET'])
def getRoutes(request):
    routes = [
        '/api/v1/projects/',
        '/api/v1/projects/<id>/',
        '/api/v1/projects/create/',
    ]
    return Response(routes)
@api_view(['GET'])
def getProjects(request):
    projects = Project.objects.all()
    serializer = ProjectSerializer(projects, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def getProject(request, pk):
    project = None
    for i in projects:
        if i['id'] == pk:
            project = i
            break
    return Response(project)

@api_view(['GET'])
def ProjectCreate(request):
    data = request.data
    project = ProjectCreate.objects.all()
    serializer = ProjectCreateSerializer(project, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def TaskCreate(request):
    data = request.data
    project = TaskCreate.objects.all()
    serializer = TaskCreateSerializer(project, many=False)
    return Response(serializer.data)

from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView

class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        token['username'] = user.username
        token['is_manager'] = user.profile.is_manager
        token['is_admin'] = user.profile.is_admin

        return token

class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer
