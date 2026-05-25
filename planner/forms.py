from django import forms


class TaskForm(forms.Form):
    title = forms.CharField(max_length=200, label='Назва')
    time = forms.TimeField(
        widget=forms.TimeInput(format='%H:%M', attrs={'type': 'time'}),
        label='Час',
    )
    category = forms.CharField(max_length=100, label='Категорія')
