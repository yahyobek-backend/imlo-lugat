from django.db import models


class Correct_Words(models.Model):
    word = models.CharField(max_length=50, verbose_name="So'z")

    def __str__(self):
        return self.word

    class Meta:
        verbose_name = "To'g'ri so'z"
        verbose_name_plural = "To'g'ri so'zlar"


class Incorrect_Words(models.Model):
    correct_word = models.ForeignKey(
        Correct_Words,
        on_delete=models.CASCADE,
        related_name="incorrect_words",
        verbose_name="To'g'ri so'z"
    )
    word = models.CharField(max_length=50, verbose_name="So'z")

    def __str__(self):
        return self.word

    class Meta:
        verbose_name = "Noto'g'ri so'z"
        verbose_name_plural = "Noto'g'ri so'zlar"
