from django.contrib import admin
from .models import Project, Module, Task, Timesheet

admin.site.register(Project)
admin.site.register(Module)
admin.site.register(Task)
admin.site.register(Timesheet)
