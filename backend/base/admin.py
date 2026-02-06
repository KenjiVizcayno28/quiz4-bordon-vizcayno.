from django.contrib import admin
from .models import *
from django import forms
from django.contrib.auth import get_user_model
# Register your models here.

User = get_user_model()
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('created','in_progress','completed','overdue')

@admin.register(Task)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('created','in_progress','completed','overdue')

class user_assignedForm(forms.ModelForm):
    class Meta:
        model = ProjectCreate
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['user_assigned'].queryset = User.objects.filter(is_active=True)

class user_assignedtaskForm(forms.ModelForm):
    class Meta:
        model = TaskCreate
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['user_assigned'].queryset = User.objects.filter(is_active=True)


@admin.register(ProjectCreate)
class ProjectCreateAdmin(admin.ModelAdmin):
    form = user_assignedForm
    list_display = ('user_assigned',)
    search_fields = ('user_assigned__username', 'user_assigned__email')

@admin.register(TaskCreate)
class TaskCreateAdmin(admin.ModelAdmin):
    form = user_assignedtaskForm
    list_display = ('user_assigned',)
    search_fields = ('user_assigned__username', 'user_assigned__email')