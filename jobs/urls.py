from django.urls import path
from . import views

urlpatterns = [
    path('', views.job_list, name='job_list'),

    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='user_login'),
    path('logout/', views.user_logout, name='user_logout'),

    path('job/<int:id>/', views.job_detail, name='job_detail'),
    path('apply/<int:id>/', views.apply_job, name='apply_job'),
    path('my-applications/', views.my_applications, name='my_applications'),

    path('manage-jobs/', views.manage_jobs, name='manage_jobs'),
    path('add-job/', views.add_job, name='add_job'),
    path('edit-job/<int:id>/', views.edit_job, name='edit_job'),
    path('delete-job/<int:id>/', views.delete_job, name='delete_job'),
    path('view-applications/', views.view_applications, name='view_applications'),
]