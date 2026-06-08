from django import forms
from .models import Timesheet, Module, Task


class TimesheetForm(forms.ModelForm):
    class Meta:
        model = Timesheet
        fields = ['project', 'module', 'task', 'date', 'hours', 'notes']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})

        self.fields['module'].queryset = Module.objects.none()
        self.fields['task'].queryset = Task.objects.none()

        if 'project' in self.data:
            try:
                project_id = int(self.data.get('project'))
                self.fields['module'].queryset = Module.objects.filter(
                    project_id=project_id
                )
            except (ValueError, TypeError):
                pass

        elif self.instance.pk and self.instance.project:
            self.fields['module'].queryset = Module.objects.filter(
                project=self.instance.project
            )

        if 'module' in self.data:
            try:
                module_id = int(self.data.get('module'))
                self.fields['task'].queryset = Task.objects.filter(
                    module_id=module_id
                )
            except (ValueError, TypeError):
                pass

        elif self.instance.pk and self.instance.module:
            self.fields['task'].queryset = Task.objects.filter(
                module=self.instance.module
            )