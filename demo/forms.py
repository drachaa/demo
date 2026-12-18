from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile, Card

# Регистрация пользователя
class RegistrationForm(UserCreationForm):
    username = forms.RegexField(
        label="Логин",
        regex=r"\A[A-Za-z0-9]+\Z",
        min_length=6,
        max_length=150
    )
    email = forms.EmailField(label="Электронная почта")

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ("full_name", "phone_number")
# Создание заявки
class CardCreationForm(forms.ModelForm):
    class Meta:
        model = Card
        fields = ("title", "data", "payments")
        widgets = {
            "data": forms.DateInput(
                format="%d.%m.%Y",
                attrs={"placeholder": "ДД.ММ.ГГГГ"}
            )
        }
class ReviewForm(forms.ModelForm):
    class Meta:
        model = Card
        fields = ("review",)

    def clean_review(self):
        review = self.cleaned_data["review"]
        if not review:
            raise forms.ValidationError("Введите отзыв")
        return review