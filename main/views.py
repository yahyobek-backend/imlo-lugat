
from django.shortcuts import render
from .models import *

# Create your views here.

def index_view(request):
    correct_word = None
    incorrect_words = None
    message = None
    search = request.GET.get('search')
    if search:
        search = search.lower()
        correct_words = Correct_Words.objects.filter(word=search)
        if correct_words.exists():
            correct_word = correct_words.first()
            incorrect_words = Incorrect_Words.objects.filter(correct_word=correct_word)
        else:
            incorrect_words = Incorrect_Words.objects.filter(word=search)
            if incorrect_words.exists():
                incorrect_word = incorrect_words.first()
                correct_word = incorrect_word.correct_word
                incorrect_words = Incorrect_Words.objects.filter(correct_word=correct_word)
            else:
                if not search.isalpha():
                    message = "Faqat harflardan iborat so'z kiriting!"
                if 'h' not in search and 'x' not in search:
                    message = "So'z tarkibida Hh va Xx mavjud emas!"
                else:
                    message = "So'z ro'yxatimizda mavjud emas!"

    context = {
        'correct_word': correct_word,
        'incorrect_words': incorrect_words,
        'search': search,
        'message': message,
    }

    return render(request, 'index.html', context)