from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Home Page
    path("", TemplateView.as_view(template_name="index.html"), name="home"),

    # Frontend Pages
    path("index.html", TemplateView.as_view(template_name="index.html")),
    path("login.html", TemplateView.as_view(template_name="login.html")),
    path("register.html", TemplateView.as_view(template_name="register.html")),
    path("products.html", TemplateView.as_view(template_name="products.html")),
    path("cart.html", TemplateView.as_view(template_name="cart.html")),
    path("checkout.html", TemplateView.as_view(template_name="checkout.html")),
    path("orders.html", TemplateView.as_view(template_name="orders.html")),
    path("dashboard.html", TemplateView.as_view(template_name="dashboard.html")),

    # Django Admin
    path("admin/", admin.site.urls),

    # REST APIs
    path("api/", include("shop.urls")),
]

# Serve static files during development
if settings.DEBUG:
    urlpatterns += static(
        settings.STATIC_URL,
        document_root=settings.STATICFILES_DIRS[0]
    )