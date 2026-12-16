from django.shortcuts import render
from .models import Exam, Question, Result

def exam_list(request):
    exams = Exam.objects.all()
    return render(request, 'exam_list.html', {'exams': exams})

def take_exam(request, exam_id):
    exam = Exam.objects.get(id=exam_id)
    questions = exam.questions.all()

    if request.method == 'POST':
        student_name = request.POST.get('student_name', '').strip()
        score = 0
        total = questions.count()

        for q in questions:
            selected = request.POST.get(f'question_{q.id}')
            if selected == q.correct_answer:
                score += 1

        Result.objects.create(
            student_name=student_name or 'Anonymous',
            exam=exam,
            score=score,
            total=total
        )

        return render(request, 'exam_result.html', {
            'student_name': student_name or 'Anonymous',
            'exam': exam,
            'score': score,
            'total': total,
        })

    return render(request, 'take_exam.html', {'exam': exam, 'questions': questions})