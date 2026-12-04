from django.contrib import messages
from django.shortcuts import redirect, render

from .models import youtube


# Create your views here.
def upload(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        audio = request.FILES.get('audio')
        video = request.FILES.get('video')
        image = request.FILES.get('image')
        youtube.objects.create(title=title, audio=audio, video=video, image=image)
    return render(request, 'upload.html')


def display(request, id):
    try:
        obj = youtube.objects.get(id=id)
    except youtube.DoesNotExist:
        messages.error(request, 'The requested media item was not found.')
        return render(request, 'display.html', {'obj1': None}, status=404)

    messages.success(request, 'Media item loaded successfully.')
    return render(request, 'display.html', {'obj1': obj})


def displaymulti(request):
    obj = youtube.objects.all()
    has_items = obj.exists()
    if has_items:
        messages.success(request, 'Media items loaded successfully.')
    if not has_items:
        messages.error(request, 'No media items were found.')
    return render(request, 'displaymulti.html', {'obj1': obj})

def deletemedia(request, id):
    try:
        obj = youtube.objects.get(id=id)
        obj.delete()
        messages.success(request, 'Media item deleted successfully.')
    except youtube.DoesNotExist:
        messages.error(request, 'The requested media item was not found.')
    return redirect('displaymulti')

def updatemedia(request, id):
    try:
        obj = youtube.objects.get(id=id)
    except youtube.DoesNotExist:
        messages.error(request, 'The requested media item was not found.')
        return render(request, 'update.html', {'obj1': None}, status=404)

    if request.method == 'POST':
        title = request.POST.get('title')
        audio = request.FILES.get('audio')
        video = request.FILES.get('video')
        image = request.FILES.get('image')

        if title:
            obj.title = title
        if audio:
            obj.audio = audio
        if video:
            obj.video = video
        if image:
            obj.image = image
        obj.save()
        messages.success(request, 'Media item updated successfully.')
        return redirect('displaymulti')
    return render(request, 'update.html', {'obj1': obj})