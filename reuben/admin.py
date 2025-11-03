from django.contrib import admin

from .models import Answer, Email, FiftyMan, HundredThousander, MillionBeforeJudge, People, Question, Questions, Tems, TenMan, TenThousander, ThousandMan, Сenturion


admin.site.register(Email)

admin.site.register(TenMan)

admin.site.register(FiftyMan)

admin.site.register(ThousandMan)

admin.site.register(Question)

admin.site.register(Answer)

admin.site.register(TenThousander)

admin.site.register(HundredThousander)

admin.site.register(MillionBeforeJudge)

admin.site.register(Сenturion)

admin.site.register(People)

admin.site.register(Tems)

admin.site.register(Questions)





# @admin.register(Email)
# class EmailAdmin(admin.ModelAdmin):
#     list_display = ('id', 'name', 'surname',
#                     'patronymic', 'reason', 'signature')
#     search_fields = ('name', 'surname', 'patronymic', 'reason')
#     list_filter = ('reason',)
#     ordering = ('id',)


# @admin.register(TenMan)
# class TenManAdmin(admin.ModelAdmin):
#     list_display = ('id', 'date', 'name', 'surname',
#                     'patronymic', 'reason', 'signature')
#     search_fields = ('name', 'surname', 'patronymic', 'reason')
#     list_filter = ('date',)
#     ordering = ('id',)


# @admin.register(FiftyMan)
# class FiftyManAdmin(admin.ModelAdmin):
#     ist_display = ('id', 'date', 'name', 'surname',
#                    'patronymic', 'reason', 'signature')
#     search_fields = ('name', 'surname', 'patronymic', 'reason')
#     list_filter = ('date',)
#     ordering = ('id',)


# @admin.register(ThousandMan)
# class ThousandManAdmin(admin.ModelAdmin):
#     ist_display = ('id', 'date', 'name', 'surname',
#                    'patronymic', 'reason', 'signature')
#     search_fields = ('name', 'surname', 'patronymic', 'reason')
#     list_filter = ('date',)
#     ordering = ('id',)