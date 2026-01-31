
from django.shortcuts import render
from django.http import HttpResponse
from .models import Datas

def home(request):
    return render(request, 'test2.html')


def register_form_submission(request):
    if request.method == "POST":
        var1 = Datas(
            studentName=request.POST.get('studentName'),
            studentId=request.POST.get('studentId'),
            Mail=request.POST.get('Mail'),
            Contacts=request.POST.get('Contacts')
        )
        var1.save()
        return render(request, 'test2.html')


