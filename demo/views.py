from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.db import transaction
from .models import Card
from .forms import RegistrationForm, ProfileForm, CardCreationForm, ReviewForm 

# Регистрация
def register_view(request):
    form = RegistrationForm(request.POST or None)
    profile_form = ProfileForm(request.POST or None)

    if request.method == "POST":
        if form.is_valid() and profile_form.is_valid():
            with transaction.atomic():
                user = form.save()
                profile = profile_form.save(commit=False)
                profile.user = user
                profile.save()

            return redirect("login")

    return render(request, "demo/form.html", {
        "form": form,
        "profile_form": profile_form,
        "title": "Регистрация"
    })


# Авторизация
def login_view(request):
    form = AuthenticationForm(request, data=request.POST or None)

    if request.method == "POST" and form.is_valid():
        user = form.get_user()
        login(request, user)

        if user.is_staff:
            return redirect("admin:index")

        return redirect("card_list")

    return render(request, "demo/form.html", {
        "form": form,
        "title": "Авторизация"
    })


# Мои заявки
@login_required
def card_list(request):
    cards = Card.objects.filter(user=request.user)

    return render(request, "demo/card_list.html", {
        "cards": cards
    })


# Создание заявки
@login_required
def card_create(request):
    form = CardCreationForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        card = form.save(commit=False)
        card.user = request.user
        card.save()

        return redirect("card_list")

    return render(request, "demo/form.html", {
        "form": form,
        "title": "Новая заявка"
    })


# Добавление отзыва
@login_required
def review_create(request, pk):
    card = get_object_or_404(
        Card,
        pk=pk,
        user=request.user,
        status="complited",
        review=""
    )

    form = ReviewForm(request.POST or None, instance=card)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("card_list")

    return render(request, "demo/form.html", {
        "form": form,
        "title": "Оставить отзыв"
    })


# Create your views here.
