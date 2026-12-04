from django.db import models
from django.utils import timezone


class Reader(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="Ім'я")
    last_name = models.CharField(max_length=100, verbose_name="Прізвище")
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    email = models.EmailField(verbose_name="Email")
    registration_date = models.DateField(
        default=timezone.now,
        verbose_name="Дата запису"
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name="Назва")
    author = models.CharField(max_length=150, verbose_name="Автор")
    publication_year = models.PositiveIntegerField(
        verbose_name="Рік видання"
    )
    genre = models.CharField(max_length=100, verbose_name="Стиль")
    publisher = models.CharField(max_length=150, verbose_name="Видавництво")

    def __str__(self):
        return self.title

    @property
    def is_available(self):
        return not self.loans.filter(return_date__isnull=True).exists()


class Loan(models.Model):
    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name='loans',
        verbose_name="Книга"
    )
    reader = models.ForeignKey(
        Reader,
        on_delete=models.CASCADE,
        related_name='loans',
        verbose_name="Читач"
    )
    issue_date = models.DateField(
        default=timezone.now,
        verbose_name="Дата видачі"
    )
    return_date = models.DateField(
        null=True,
        blank=True,
        verbose_name="Дата повернення"
    )

    def __str__(self):
        return f"{self.book} — {self.reader}"