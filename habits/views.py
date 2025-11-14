from django.shortcuts import render, redirect, get_object_or_404
from .models import Habit
from datetime import date

def habit_list(request):
    habits = Habit.objects.all()
    return render(request, 'habit_list.html', {'habits': habits})

def add_habit(request):
    if request.method == 'POST':
        name = request.POST['name']
        description = request.POST['description']
        frequency = request.POST['frequency']
        start_date = request.POST['start_date']
        Habit.objects.create(
            name=name,
            description=description,
            frequency=frequency,
            start_date=start_date
        )
        return redirect('habit_list')
    return render(request, 'add_habit.html')

def edit_habit(request, id):
    habit = get_object_or_404(Habit, id=id)
    if request.method == 'POST':
        habit.name = request.POST['name']
        habit.description = request.POST['description']
        habit.frequency = request.POST['frequency']
        start_date = request.POST.get('start_date')
        if start_date:
            habit.start_date = start_date

        habit.save()
        return redirect('habit_list')
    return render(request, 'edit_habit.html', {'habit': habit})

def delete_habit(request, id):
    habit = get_object_or_404(Habit, id=id)
    habit.delete()
    return redirect('habit_list')

from django.utils import timezone

def mark_completed(request, id):
    habit = get_object_or_404(Habit, id=id)
    today = timezone.now().date()

    if habit.last_completed_date != today:
        habit.update_streak()

    return redirect('habit_list')
