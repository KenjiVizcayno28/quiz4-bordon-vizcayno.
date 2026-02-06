from django.contrib import admin
from .models import *
# Register your models here.

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('created','in_progress','completed','overdue')

@admin.register(Task)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('created','in_progress','completed','overdue')