from django.contrib import admin
from .models import Category ,MenuItem ,Order,critics_and_suggestions
# Register your models here.
# admin.site.register(Place)
admin.site.register(Category)
admin.site.register(MenuItem)
admin.site.register(Order)
admin.site.register(critics_and_suggestions)