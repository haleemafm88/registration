from django.shortcuts import render
from .forms import LoginForm

def greeting(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['full_name']
            return render(request, 'success.html', {'name': name})
    else:
        form = LoginForm()

    return render(request, 'index.html', {'form': form})




