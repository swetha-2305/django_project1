from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse

from .models import Timesheet, Module, Task
from .forms import TimesheetForm


# READ + CREATE
def timesheet_list(request):

    entries = Timesheet.objects.all().order_by('-date')

    if request.method == "POST":

        form = TimesheetForm(request.POST)

        if form.is_valid():

            timesheet = form.save(commit=False)
            timesheet.user = request.user
            timesheet.save()

            return JsonResponse({
                'status': 'success'
            })

        return JsonResponse({
            'status': 'error',
            'errors': form.errors
        })

    form = TimesheetForm()

    return render(
        request,
        'timesheets/timesheet_list.html',
        {
            'entries': entries,
            'form': form
        }
    )


# UPDATE
def timesheet_update(request, pk):

    entry = get_object_or_404(
        Timesheet,
        pk=pk
    )

    if request.method == "POST":

        form = TimesheetForm(
            request.POST,
            instance=entry
        )

        if form.is_valid():

            form.save()

            return JsonResponse({
                'status': 'success'
            })

        return JsonResponse({
            'status': 'error',
            'errors': form.errors
        })

    form = TimesheetForm(
        instance=entry
    )

    return render(
        request,
        'timesheets/timesheet_form.html',
        {
            'form': form
        }
    )


# DELETE
def timesheet_delete(request, pk):

    entry = get_object_or_404(
        Timesheet,
        pk=pk
    )

    if request.method == "POST":

        entry.delete()

        return JsonResponse({
            'status': 'success'
        })

    return render(
        request,
        'timesheets/timesheet_confirm_delete.html',
        {
            'entry': entry
        }
    )


# MODULES
def load_modules(request):

    project_id = request.GET.get('project_id')

    modules = Module.objects.filter(
        project_id=project_id
    )

    data = []

    for module in modules:

        data.append({
            'id': module.id,
            'name': module.name
        })

    return JsonResponse(
        data,
        safe=False
    )


# TASKS
def load_tasks(request):

    module_id = request.GET.get('module_id')

    tasks = Task.objects.filter(
        module_id=module_id
    )

    data = []

    for task in tasks:

        data.append({
            'id': task.id,
            'title': task.title
        })

    return JsonResponse(
        data,
        safe=False
    )