from django.shortcuts import render
from django.http import HttpResponse

def members(request):
    return HttpResponse("<h2>a b c d e f g  🐵<h2>")