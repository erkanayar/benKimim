from django.urls import path

from . import views
from .models import LegalPage

app_name = "pages"

Kind = LegalPage.Kind
urlpatterns = [
    path("hakkimizda/", views.about, name="about"),
    path("gizlilik-politikasi/", views.legal_page, {"kind": Kind.PRIVACY}, name=Kind.PRIVACY),
    path("kvkk-aydinlatma-metni/", views.legal_page, {"kind": Kind.KVKK}, name=Kind.KVKK),
    path("kullanim-kosullari/", views.legal_page, {"kind": Kind.TERMS}, name=Kind.TERMS),
    path("cerez-politikasi/", views.legal_page, {"kind": Kind.COOKIES}, name=Kind.COOKIES),
    path("iletisim/", views.legal_page, {"kind": Kind.CONTACT}, name=Kind.CONTACT),
]
