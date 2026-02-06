from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
# Create your views here.
@api_view(['GET'])
def getRoutes(request):
    routes = [
        '/api/v1/projects/',
        '/api/v1/projects/<id>/',
    ]
    return Response(routes)
@api_view(['GET'])
def getProjects(request):
    return Response(projects)

@api_view(['GET'])
def getProject(request, pk):
    project = None
    for i in projects:
        if i['_id'] == pk:
            project = i
            break
    return Response(project)
