from django.shortcuts import render
from django.http import HttpResponse

def post(request):
    template = 'home/post.html'
    return render(request,template)

def postDetails(request):
    template = 'home/postDetails.html'
    return render(request,template)