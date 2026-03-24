from django.shortcuts import render
from .forms import UserRegistrationForm

def home(request):
    name='SWAYAM'
    nums=[2,3,44,5]
    context= {
        'name':name,
        'nums':nums
    }
    return render(request,'home.html',context)

def login(request):
    return render(request,'login.html')

def reg(request):
    form = UserRegistrationForm()
    if request.method == 'GET':
        return render(request,'reg.html',{'form':form})
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request,'reg.html',{'form':form})
        else:
            return render(request,'reg.html',{'form':form})


# Create your views here.
