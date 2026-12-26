from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path
from django.views.generic import TemplateView

admin.site.site_header = "Educa — администрирование"

# Маршруты связывают адреса с представлениями. as_view() превращает класс в обработчик запроса.
urlpatterns = [
    path("", TemplateView.as_view(template_name="home.html"), name="home"),
    path("admin/", admin.site.urls),
    path("courses/", include("courses.urls")),
    # Встроенный LoginView проверяет форму входа и создаёт сеанс пользователя.
    path("accounts/login/", auth_views.LoginView.as_view(), name="login"),
    # Встроенный LogoutView завершает сеанс при POST-запросе.
    path("accounts/logout/", auth_views.LogoutView.as_view(), name="logout"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
