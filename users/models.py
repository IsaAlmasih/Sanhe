from django.db import models


class User(models.Model):

    TYPE_PEOPLE = [
        ("Человек", "Человек"),
        ("Десятник", "Десятник"),
        ("Пятидесятник", "Пятидесятник"),
        ("Сотник", "Сотник"),
        ("Тысячник", "Тысячник"),
        ("Десятитысячник", "Десятитысячник"),
        ("Стотысячник", "Стотысячник"),
        ("Миллионник", "Миллионник"),
        ("Судья", "Судья"),
    ]

    name = models.CharField(
        max_length=255,
        verbose_name="Название",
        null=False,
    )
    email = models.CharField(max_length=255, verbose_name="Почты", null=False)
    password = models.CharField(
        max_length=16, verbose_name="Пароль", null=False)
    type = models.CharField(
        max_length=16,
        verbose_name="Тип человека",
        null=False,
        choices=TYPE_PEOPLE
    )

    class Meta:
        verbose_name = "Пользователь"

    def __str__(self):
        return f"{self.name}, {self.email}, {self.type}"

    # Таблица судей
