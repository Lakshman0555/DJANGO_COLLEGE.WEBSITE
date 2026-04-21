from django.shortcuts import render,redirect 
from .models import Student
from .serializers import StudentSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .forms import SignupForm
from django.contrib.auth import login , authenticate

# Create your views here.
def home(request):
    return render(request,'django_college/home.html')


def about(request):
    return render(request,'django_college/about.html')

def departments(request):
    return render(request, 'django_college/departments.html')

def academics(request):
    return render(request, 'django_college/academics.html')

def admissions(request):
    return render(request, 'django_college/admissions.html')

def gurukul_facilities(request):
    return render(request, 'django_college/gurukul_facilities.html')

def achievements(request):
    return render(request, 'django_college/achievements.html')

def contact(request):
    return render(request, 'django_college/contact.html')

def placements(request):
    return render(request, 'django_college/placements.html')

@api_view(['GET'])
def list_students(request):
    if request.method == 'GET':
        students = Student.objects.all()
        serializer = StudentSerializer(students,many=True)
        return Response(serializer.data)
    

def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            login(request,user)
            return redirect('login')
    else:
        form = SignupForm()

    return render(request, 'django_college/signup.html',{'form': form})

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')   # ✅ best practice
        else:
            return render(request, 'django_college/login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'django_college/login.html')