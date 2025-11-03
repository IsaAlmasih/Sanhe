from django.http import HttpResponse
from django.shortcuts import redirect, render

from .models import Answer, Email, FiftyMan, HundredThousander, MillionBeforeJudge, People, Question, Questions, Tems, TenMan, TenThousander, ThousandMan, Сenturion

# Create your views here.


def email_list(request):
    emails = Email.objects.all()
    word = request.GET.get('word', '')
    return render(request, 'email_list.html', {'emails': emails, 'word': word})



def people(request):
    people = People.objects.all()
    return render(request, 'millionBeforeJudge_list.html', {'people': people})



def tenMan_list(request):
    tenMan = TenMan.objects.all()
    word = request.GET.get('word', '')
    return render(request, 'tenMan_list.html', {'tenMan': tenMan, 'word': word})



def fiftyMan_list(request):
    fiftyMan = FiftyMan.objects.all()
    word = request.GET.get('word', '')
    return render(request, 'fiftyMan_list.html', {'fiftyMan': fiftyMan, 'word': word})



def thousandMan_list(request):
    thousandMan = ThousandMan.objects.all()
    word = request.GET.get('word', '')
    return render(request, 'thousandMan_list.html', {'thousandMan': thousandMan, 'word': word})


def questions_view(request):
    questions = Question.objects.prefetch_related(
        'answer_set').all().order_by('nymb')
    return render(request, 'questions.html', {'questions': questions})


def submit_answers(request):
    if request.method == 'POST':
        selected_answers = {}
        for key, value in request.POST.items():
            if key.startswith('question_'):
                question_id = key.replace('question_', '')
                if isinstance(value, list):
                    selected_answers[question_id] = value
                else:
                    selected_answers[question_id] = [value]
        print("Выбранные ответы:", selected_answers)
        return HttpResponse("Спасибо за ответы!")
    return redirect('questions_view')


def question_list(request):
    question = Question.objects.all()
    return render(request, 'question_list.html', {'question': question, })


def answer_list(request):
    answer = Answer.objects.all()
    return render(request, 'answer_list.html', {'answer': answer, })


def dossier_list(request):
    dossier = TenMan.objects.all()
    return render(request, 'dossier.html', {'dossier': dossier})

def tenThousander(request):
    tenThousander = TenThousander.objects.all()
    return render(request, 'tenThousander_list.html', {'tenThousander': tenThousander})



def hundredThousander(request):
    hundredThousander = HundredThousander.objects.all()
    return render(request, 'hundredThousander_list.html', {'hundredThousander': hundredThousander})



def millionBeforeJudge(request):
    millionBeforeJudge = MillionBeforeJudge.objects.all()
    return render(request, 'millionBeforeJudge_list.html', {'millionBeforeJudge': millionBeforeJudge})



def centurion(request):
    centurion = Сenturion.objects.all()
    return render(request, 'centurion_list.html', {'centurion': centurion})


def tems(request):
    tems = Tems.objects.all()
    questions = Questions.objects.all()
    return render(request, 'centurion_list.html', {'tems': tems, 'questions': questions})
