from django.shortcuts import render

# Vue pour la page d'accueil
def home(request):
    return render(request, "portfolio/home.html")

# Vue pour la page À propos
def about(request):
    return render(request, "portfolio/about.html")

# Vue pour la page Compétences
def skills(request):
    return render(request, "portfolio/skills.html")

# Vue pour la page Projets
def projects(request):
    return render(request, "portfolio/projects.html")

# Vue pour la page Contact

from django.shortcuts import render, redirect
from .models import ContactMessage

def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        return render(request, "portfolio/contact.html", {
            "success": True
        })

    return render(request, "portfolio/contact.html")
