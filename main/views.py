from django.shortcuts import render
from .models import Teacher, Student, Event


def home(request):
    return render(request, 'home.html')


from .models import History

def history(request):
    data = History.objects.all()
    return render(request, 'history.html', {'data': data})


def teachers(request):
    directors = Teacher.objects.filter(is_director=True)
    admins = Teacher.objects.filter(is_admin=True)
    teachers = Teacher.objects.filter(is_teacher=True)

    return render(request, 'teachers.html', {'teachers': teachers,})


def students(request):
    data = Student.objects.all()
    return render(request, 'students.html', {'students': data})


def events(request):
    data = Event.objects.all()
    return render(request, 'events.html', {'events': data})


def home_view(request):
    events = Event.objects.all().order_by('-date')[:3]

    context = {
        'events': events,
    }
    return render(request, 'home.html', context)


def events_view(request):
    events = Event.objects.all().order_by('date')
    return render(request, 'events.html', {'events': events})