from django.shortcuts import render

# Create your views here.

def Display(request):
    return render(request,'student-list.html')