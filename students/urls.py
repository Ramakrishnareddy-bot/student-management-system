
from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login_view'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('', views.home, name='home'),
    path('add_student/', views.add_student, name='add_student'),
    path('read_student/', views.read_student, name='read_student'),
    path('delete_student/<int:id>', views.delete_student, name='delete_student'),
    path('update_student/<int:id>', views.update_student, name='update_student'),
    path('mark_attendance/', views.mark_attendance, name='mark_attendance'),
    path('view_attendance/', views.view_attendance, name='view_attendance'),
    path('add_marks/', views.add_marks, name='add_marks'),
    path('view_marks/', views.view_marks, name='view_marks'),
    path('update_marks/<int:id>/', views.update_marks, name='update_marks'),
    path('delete_marks/<int:id>/', views.delete_marks, name='delete_marks'),
    path('logout/', views.logout_view, name='logout'),
]
