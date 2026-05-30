from django.urls import path
from .views import TaskList, TaskDetail, SubtaskList, SubtaskDetail, SignupAPIView, LoginAPIView

urlpatterns = [
    # Auth endpoints
    path('auth/signup/', SignupAPIView.as_view(), name='auth_signup'),
    path('auth/login/', LoginAPIView.as_view(), name='auth_login'),

    # Task endpoints
    path('tasks/', TaskList.as_view(), name='task_list'),
    path('tasks/<int:pk>', TaskDetail.as_view(), name='task_details'),

    # Subtask endpoints
    path('subtasks/', SubtaskList.as_view(), name='subtask_list'),
    path('subtasks/<int:pk>', SubtaskDetail.as_view(), name='subtask_details'),
]
