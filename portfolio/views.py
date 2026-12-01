from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Profile, Education, Skill, Project, Experience
from .forms import ContactForm

def home(request):
    profile = Profile.objects.first()
    educations = Education.objects.all()
    skills = Skill.objects.all()
    projects = Project.objects.all()
    experiences = Experience.objects.all()

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Pesan Anda berhasil dikirim.')
            return redirect('home')
    else:
        form = ContactForm()

    context = {
        'profile': profile,
        'educations': educations,
        'skills': skills,
        'projects': projects,
        'experiences': experiences,
        'form': form,
    }
    return render(request, 'portfolio/home.html', context)

