from django.shortcuts import render

def home(request):
    return render(request, 'hotel/home.html')

def about(request):
    return render(request, 'hotel/about.html')

def rooms(request):
    return render(request, 'hotel/rooms.html')

def amenities(request):
    return render(request, 'hotel/amenities.html')

def contact(request):
    return render(request, 'hotel/contact.html')

def gallery(request):
    return render(request, 'hotel/gallery.html')
