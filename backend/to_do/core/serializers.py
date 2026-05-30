from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Task, Subtask

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'email']

class SubtaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subtask
        fields = ['id', 'task', 'title', 'completed']

class TaskSerializer(serializers.ModelSerializer):
    subtasks = SubtaskSerializer(many=True, read_only=True)

    class Meta:
        model = Task
        fields = ['id', 'user', 'title', 'description', 'completed', 'status', 'priority', 'category', 'due_date', 'subtasks']
        read_only_fields = ['user']
