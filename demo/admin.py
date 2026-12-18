from django.contrib import admin
from .models import Card

@admin.register(Card)
class CardAdmin(admin.ModelAdmin):
    list_display = ("user", "title", "data", "payments", "status")
    list_filter=("status",)
    list_editable =("status",)
    list_per_page = 6

# Register your models here.
