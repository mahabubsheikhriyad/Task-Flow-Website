from rest_framework import generics, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from .models import Task, Subtask
from .serializers import TaskSerializer, SubtaskSerializer, UserSerializer

# ----------------- AUTHENTICATION VIEWS -----------------

class SignupAPIView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')

        if not email or not password:
            return Response({'error': 'Please provide both email and password.'}, status=status.HTTP_400_BAD_REQUEST)

        # Check if email already exists
        if User.objects.filter(username=email).exists():
            return Response({'error': 'A user with this email already exists.'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            # Create user (we use email as the username)
            user = User.objects.create_user(username=email, email=email, password=password)
            token, _ = Token.objects.get_or_create(user=user)
            
            return Response({
                'token': token.key,
                'user': UserSerializer(user).data
            }, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class LoginAPIView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')

        if not email or not password:
            return Response({'error': 'Please provide both email and password.'}, status=status.HTTP_400_BAD_REQUEST)

        # Authenticate using email as username
        user = authenticate(username=email, password=password)

        if user is not None:
            token, _ = Token.objects.get_or_create(user=user)
            return Response({
                'token': token.key,
                'user': UserSerializer(user).data
            }, status=status.HTTP_200_OK)
        else:
            return Response({'error': 'Invalid email or password.'}, status=status.HTTP_400_BAD_REQUEST)


# ----------------- TASK VIEWS -----------------

class TaskList(generics.ListCreateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Only return tasks belonging to the authenticated user
        return Task.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        # Auto-associate the task with the logged-in user
        serializer.save(user=self.request.user)


class TaskDetail(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Only query tasks belonging to the authenticated user
        return Task.objects.filter(user=self.request.user)


# ----------------- SUBTASK VIEWS -----------------

class SubtaskList(generics.ListCreateAPIView):
    serializer_class = SubtaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Only return subtasks for tasks belonging to the user
        return Subtask.objects.filter(task__user=self.request.user)

    def perform_create(self, serializer):
        # Security validation: make sure parent task belongs to the authenticated user
        task_id = self.request.data.get('task')
        try:
            task = Task.objects.get(id=task_id, user=self.request.user)
            serializer.save(task=task)
        except Task.DoesNotExist:
            raise permissions.exceptions.PermissionDenied("You do not own this parent task.")


class SubtaskDetail(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = SubtaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Only query subtasks belonging to user's tasks
        return Subtask.objects.filter(task__user=self.request.user)