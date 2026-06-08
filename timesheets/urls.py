from django.urls import path
from . import views

urlpatterns = [
    path('', views.timesheet_list, name='timesheet_list'),

    path(
        'ajax/load-modules/',
        views.load_modules,
        name='ajax_load_modules'
    ),

    path(
        'ajax/load-tasks/',
        views.load_tasks,
        name='ajax_load_tasks'
    ),

    path(
        'update/<int:pk>/',
        views.timesheet_update,
        name='timesheet_update'
    ),

    path(
        'delete/<int:pk>/',
        views.timesheet_delete,
        name='timesheet_delete'
    ),
]