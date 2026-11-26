
# Create your views here.
from django.shortcuts import render

def live(request):
    return render(request, "Main/qubrix_live.html")