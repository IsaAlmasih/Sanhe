from django.urls import path

from .views import answer_list, centurion, email_list, fiftyMan_list, hundredThousander, millionBeforeJudge, people, question_list, tems, tenMan_list, tenThousander, thousandMan_list, questions_view, submit_answers, dossier_list

urlpatterns = [
    path('email/', email_list, name='email_list'),
    path('people/', people, name='people'),
    path('tenMan/', tenMan_list, name='tenMan_list'),
    path('fiftyMan/', fiftyMan_list, name='fiftyMan_list'),
    path('centurion', centurion, name='centurion'),
    path('thousandMan/', thousandMan_list, name='thousandMan_list'),
    path('hundredThousander', hundredThousander, name='hundredThousander'),
    path('millionBeforeJudge', millionBeforeJudge, name='millionBeforeJudge'),
    path('tems/', tems, name='tems'),
    path('question', question_list, name='question_list'),
    path('answer', answer_list, name='answer_list'),
    path('questions_view', questions_view, name='questions_view'),
    path('submit_answers', submit_answers, name='submit_answers'),
    path('dossier/', dossier_list, name='dossier_list'),
]


# tenMan
# fiftyMan
# centurion
# thousandMan
# tenThousander
# hundredThousander_list.html
# millionBeforeJudge_list.html



# Как быстро скопировать базу из проекта в проект?
# Как быть с сообщениями?

