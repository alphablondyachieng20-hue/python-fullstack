from django.shortcuts import render
from .models import Exam, Question, Result

import csv
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import redirect
from .models import Exam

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

@staff_member_required
def upload_questions_csv(request):
    if request.method == 'POST':
        csv_file = request.FILES.get('csv_file')
        exam_id = request.POST.get('exam_id')
        if not csv_file or not exam_id:
            return render(request, 'upload_csv.html', {
                'exams': Exam.objects.all(),
                'error': 'Please select an exam and a CSV file.'
            })
        
        exam = Exam.objects.get(id=exam_id)
        decoded = csv_file.read().decode('utf-8')
        reader = csv.DictReader(decoded.splitlines())
        
        count = 0
        for row in reader:
            Question.objects.create(
                exam=exam,
                text=row['text'],
                option_a=row['option_a'],
                option_b=row['option_b'],
                option_c=row['option_c'],
                option_d=row['option_d'],
                correct_answer=row['correct_answer'].upper()
            )
            count += 1
        
        return render(request, 'upload_csv.html', {
            'exams': Exam.objects.all(),
            'success': f'{count} questions uploaded successfully!'
        })
    
    return render(request, 'upload_csv.html', {'exams': Exam.objects.all()})
@staff_member_required
def teacher_dashboard(request):
    results = Result.objects.all().order_by('-submitted_at')
    exams = Exam.objects.all()
    return render(request, 'teacher_dashboard.html', {
        'results': results,
        'exams': exams,
    })