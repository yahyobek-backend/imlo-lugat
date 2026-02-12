from django.contrib import admin
from .models import Correct_Words, Incorrect_Words


class IncorrectWordsInline(admin.TabularInline):
    model = Incorrect_Words
    extra = 1


@admin.register(Correct_Words)
class CorrectWordsAdmin(admin.ModelAdmin):
    inlines = [IncorrectWordsInline]
    list_display = ("word",)


@admin.register(Incorrect_Words)
class IncorrectWordsAdmin(admin.ModelAdmin):
    list_display = ("word", "correct_word")
