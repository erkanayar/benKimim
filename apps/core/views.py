from django.shortcuts import render


def home(request):
    """Temporary Phase 1 landing page; replaced by the real home page in Phase 3."""
    return render(request, "core/home.html")
