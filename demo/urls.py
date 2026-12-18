from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views
urlpatterns = [
    path("", views.card_list, name="card_list"),
    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", LogoutView.as_view(next_page="login"), name="logout"),
    path("create/", views.card_create, name="card_create"),
    path("review/<int:pk>/", views.review_create, name="review"),
]