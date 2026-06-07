#from django.http import HttpResponse
#from django.http import *
from django.shortcuts import render
# def func(request):
#     return render(request, 'video.html ')
# def func(request):
#     return render(request, "approject\home.html")
# def contact(request):
#     return HttpResponse("Contact")
# def about(request):
#     return HttpResponse("About")

# def index(request):
#     return HttpResponse("index")

def index(request):
    return render(request, 'video.html')

# from django.shortcuts import render
# from .models import HeroImage, MenuButton, ContentBlock
#
# def index(request):
#     hero = HeroImage.objects.first()
#     menu_buttons = MenuButton.objects.all()
#     content_block = ContentBlock.objects.filter(is_active=True).first()
#
#     context = {
#         'hero': hero,
#         'menu_buttons': menu_buttons,
#         'content_block': content_block,
#     }
#     return render(request, 'video.html', context)