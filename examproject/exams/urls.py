from django.contrib import admin
from django.urls import path
from quiz import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.exam_list, name='exam_list'),
    path('exam/<int:exam_id>/', views.take_exam, name='take_exam'),
    path('upload-questions/', views.upload_questions_csv, name='upload_questions_csv'),
    path('teacher/', views.teacher_dashboard, name='teacher_dashboard'),
]