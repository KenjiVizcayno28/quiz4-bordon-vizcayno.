from django.db import models
from django.contrib.auth import get_user_model
from django.db.models import Q

# Create your models here.
User = get_user_model()

class Project(models.Model):
    name = models.CharField(max_length=200, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    created = models.BooleanField(default=False)
    in_progress = models.BooleanField(default=False)
    completed = models.BooleanField(default=False)
    overdue = models.BooleanField(default=False)
    hours_consumed = models.IntegerField(null=True, blank=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.name

class Task(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='tasks')
    name = models.CharField(max_length=200, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    created = models.BooleanField(default=False)
    in_progress = models.BooleanField(default=False)
    completed = models.BooleanField(default=False)
    overdue = models.BooleanField(default=False)
    hours_consumed = models.IntegerField(null=True, blank=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.name

class ProjectCreate(models.Model):
    project = models.CharField(max_length=200, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    user_assigned = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'profile__is_manager': True}, related_name='profiles')
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    def __str__(self):
        return self.project

class TaskCreate(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='taskcreate')
    name = models.CharField(max_length=200, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    user_assigned = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to=Q(profile__is_manager=True) | Q(is_superuser=True), related_name='taskprofiles')
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    is_manager = models.BooleanField(default=False)
    is_admin = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username