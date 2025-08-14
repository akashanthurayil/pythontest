from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseRedirect
from django.urls import reverse
from .models import URL
from .forms import URLForm

def home(request):
    if request.method == 'POST':
        form = URLForm(request.POST)
        if form.is_valid():
            url = form.save()
            return redirect('shortener:created', short_code=url.short_code)
    else:
        form = URLForm()
    return render(request, 'shortener/index.html', {'form': form})

def created(request, short_code):
    url = get_object_or_404(URL, short_code=short_code)
    return render(request, 'shortener/created.html', {'short_url': request.build_absolute_uri(reverse('shortener:redirect', args=[short_code])), 'original_url': url.original_url})

def redirect_url(request, short_code):
    url = get_object_or_404(URL, short_code=short_code)
    return HttpResponseRedirect(url.original_url)