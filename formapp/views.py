from django.shortcuts import redirect, render
from .form import createForm
from .models import user

# Create your views here.
def index(request):
    if request.method == 'POST':
        form = createForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            # retrieve any checkbox list named 'otherInfo' and store as comma-separated
            other = request.POST.getlist('otherInfo')
            obj.other_info = ','.join(other)
            obj.save()
            return redirect('success')
    else:
        form = createForm()
    
    return render(request, 'index.html', {'form':form})


def success(request):
    return render(request, 'success.html')