from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.template.loader import render_to_string
from django.views.decorators.http import require_POST

from .models import Student
from .forms import StudentForm


def _rows_html(request):
    students = Student.objects.all()
    return render_to_string('student_rows.html',
                            {'students': students}, request=request)


# READ
def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})


# CREATE
@require_POST
def student_create(request):
    form = StudentForm(request.POST)
    if form.is_valid():
        form.save()
        return JsonResponse({'ok': True, 'html': _rows_html(request)})
    return JsonResponse({'ok': False, 'errors': form.errors}, status=400)


# UPDATE
def student_update(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return JsonResponse({'ok': True, 'html': _rows_html(request)})
        return JsonResponse({'ok': False, 'errors': form.errors}, status=400)

    return JsonResponse({
        'id': student.id,
        'name': student.name,
        'email': student.email,
        'course': student.course,
        'age': student.age,
    })


# DELETE
@require_POST
def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return JsonResponse({'ok': True, 'html': _rows_html(request)})