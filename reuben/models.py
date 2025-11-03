from django.db import models

# Create your models here.

from django.db.models import ForeignKey



class Email(models.Model):
    name = models.EmailField(verbose_name="Email")
    
    def __str__(self):
        return self.name



class TenMan(models.Model):
    """Сформированная десятина из колена Рувима"""
    date = models.DateField(
        max_length=255,
        verbose_name="Дата вынесения",
        null=False,
    )

    reason = models.TextField(
        # max_length=255,
        verbose_name="Досье",
        null=False,)

    name = models.CharField(
        max_length=255,
        verbose_name="Имя",
        null=False,)

    surname = models.CharField(
        max_length=255,
        verbose_name="Фамилия",
        null=False,)

    patronymic = models.CharField(
        max_length=255,
        verbose_name="Отчество",
        null=False,)

    signature = models.IntegerField(
        verbose_name="Подпись",
        null=False,)



class FiftyMan(models.Model):
    """Сформированные пятидесятники из колена Рувима"""
    date = models.CharField(
        max_length=255,
        verbose_name="Дата вынесения",
        null=False,
    )

    reason = models.TextField(
        max_length=355,
        verbose_name="Причина",
        null=False,)

    name = models.CharField(
        max_length=55,
        verbose_name="Имя",
        null=False,)

    surname = models.CharField(
        max_length=55,
        verbose_name="Фамилия",
        null=False,)

    patronymic = models.CharField(
        max_length=55,
        verbose_name="Отчество",
        null=False,)

    signature = models.IntegerField(
        verbose_name="Подпись",
        null=False,)



class ThousandMan(models.Model):
    """Сформированные тысячники из колена Рувима"""
    # дата вынесения
    date = models.DateField(
        max_length=255,
        verbose_name="Дата вынесения",
        null=False,
    )

# причина.
    reason = models.TextField(
        max_length=255,
        verbose_name="Причина",
        null=False,)

    name = models.CharField(
        max_length=255,
        verbose_name="Имя",
        null=False,)

    surname = models.CharField(
        max_length=255,
        verbose_name="Фамилия",
        null=False,)

    patronymic = models.CharField(
        max_length=255,
        verbose_name="Отчество",
        null=False,)

    signature = models.IntegerField(
        verbose_name="Подпись",
        null=False,)



class Question(models.Model):
    question = models.TextField(max_length=64, verbose_name="Вопрос")
    nymb = models.PositiveSmallIntegerField(
        default=1, verbose_name="Этап вопроса")

    class Meta:
        verbose_name = "Вопрос"
        verbose_name_plural = "Вопрос"

    def __str__(self):
        return f'Этап вопроса {self.nymb} {self.question}'



class Answer(models.Model):
    question = ForeignKey(Question, on_delete=models.CASCADE,
                          blank=True, null=True, verbose_name="Вопрос")

    answer = models.CharField(max_length=64, verbose_name="Ответ")
    question_closed = models.BooleanField(
        default=False, verbose_name="Закрытый ответ")

    class Meta:
        verbose_name = ""
        verbose_name_plural = "Ответы"

    def __str__(self):
        return f'Вопроса {self.question}'



class People(models.Model):
    """До формирования десятин из колена Рувима"""
    # дата вынесения
    date = models.DateField(
        max_length=255,
        verbose_name="Дата вынесения",
        null=False,
    )

    reason = models.TextField(
        max_length=22255,
        verbose_name="Причина",
        null=False,)

    name = models.TextField(
        max_length=255,
        verbose_name="Имя",
        null=False,)

    surname = models.TextField(
        max_length=255,
        verbose_name="Фамилия",
        null=False,)

    patronymic = models.TextField(
        max_length=255,
        verbose_name="Отчество",
        null=False,)

    signature = models.IntegerField(
        verbose_name="Подпись",
        null=False,)



class Сenturion(models.Model):
    """Сформированные сотники из колена Рувима"""
# дата вынесения
    date = models.DateField(
        max_length=255,
        verbose_name="Дата вынесения",
        null=False,
    )

# причина.
    reason = models.TextField(
        max_length=255,
        verbose_name="Причина",
        null=False,)

    name = models.CharField(
        max_length=255,
        verbose_name="Имя",
        null=False,)

    surname = models.CharField(
        max_length=255,
        verbose_name="Фамилия",
        null=False,)

    patronymic = models.CharField(
        max_length=255,
        verbose_name="Отчество",
        null=False,)

    signature = models.IntegerField(
        verbose_name="Подпись",
        null=False,)



class TenThousander(models.Model):
    """Сформированные десятитысячники из колена Рувима"""
    # дата вынесения
    date = models.DateField(
        max_length=255,
        verbose_name="Дата вынесения",
        null=False,
    )

# причина.
    reason = models.TextField(
        max_length=255,
        verbose_name="Причина",
        null=False,)

    name = models.CharField(
        max_length=255,
        verbose_name="Имя",
        null=False,)

    surname = models.CharField(
        max_length=255,
        verbose_name="Фамилия",
        null=False,)

    patronymic = models.CharField(
        max_length=255,
        verbose_name="Отчество",
        null=False,)

    signature = models.IntegerField(
        verbose_name="Подпись",
        null=False,)



class HundredThousander(models.Model):
    """Сформированные стотысячники из колена Рувима"""
    date = models.DateField(
        max_length=255,
        verbose_name="Дата вынесения",
        null=False,
    )

    reason = models.TextField(
        max_length=255,
        verbose_name="Причина",
        null=False,)

    name = models.CharField(
        max_length=255,
        verbose_name="Имя",
        null=False,)

    surname = models.CharField(
        max_length=255,
        verbose_name="Фамилия",
        null=False,)

    patronymic = models.CharField(
        max_length=255,
        verbose_name="Отчество",
        null=False,)

    signature = models.IntegerField(
        verbose_name="Подпись",
        null=False,)



class MillionBeforeJudge(models.Model):
    """Сформированные миллионники из колена Рувима"""
    date = models.DateField(
        max_length=255,
        verbose_name="Дата вынесения",
        null=False,
    )

    reason = models.TextField(
        max_length=255,
        verbose_name="Причина",
        null=False,)

    name = models.CharField(
        max_length=255,
        verbose_name="Имя",
        null=False,)

    surname = models.CharField(
        max_length=255,
        verbose_name="Фамилия",
        null=False,)

    patronymic = models.CharField(
        max_length=255,
        verbose_name="Отчество",
        null=False,)

    signature = models.IntegerField(
        verbose_name="Подпись",
        null=False,)
    
    class Meta:
        verbose_name = "Миллионник"

    def __str__(self):
        return self.name


class Tems(models.Model):
    name = models.CharField(max_length=64, verbose_name="Тема")

    def __str__(self):
        return self.name


class Questions(models.Model):
    tems = models.ForeignKey(
        to = Tems, on_delete = models.CASCADE, related_name = "messages", verbose_name = "Темы")
    questions = models.ForeignKey(
        to = Question, on_delete = models.CASCADE, related_name = "messages", verbose_name = "Вопросы")
    
