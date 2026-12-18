from django.db import models
from django.contrib.auth.models import User
from django.core.validators import RegexValidator

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(
        "ФИО", max_length=100,
        validators=[
            RegexValidator(r"\A[А-Яа-яЁё ]+\Z")
        ]
    )
    phone_number = models.CharField(
        "Телефон", max_length=100,
        validators=[
            RegexValidator(r"\A8\([0-9]{3}\)[0-9]{3}-[0-9]{2}-[0-9]{2}\Z")
        ]
    )
class Card(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    COURSES = [
        ("course1", "Основы алгоритмизации и программирования"),
        ("course2", "Основы веб-дизайна"),
        ("course3", "Основы проектирования баз данных"),
    ]
    PAYMENTS = [
        ("cash", "Наличные"),
        ("transfer", "Перевод"),
    ]
    STATUS = [
        ("new", "Новая"),
        ("progress", "В процессе"),
        ("complited", "Завершена"),
    ]
    title = models.CharField("Курс", max_length=100, choices=COURSES)
    data = models.DateField("Дата начала обучения")
    payments = models.CharField("Оплата", max_length=100, choices=PAYMENTS)
    status = models.CharField("Статус", max_length=100, choices=STATUS, default="new")
    review = models.TextField("Отзыв", blank=True)

