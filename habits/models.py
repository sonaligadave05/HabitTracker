from django.db import models
from datetime import date, timedelta

class Habit(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    frequency = models.CharField(max_length=50, help_text="e.g. Daily, Weekly")
    start_date = models.DateField()
    is_completed_today = models.BooleanField(default=False)
    last_completed_date = models.DateField(blank=True, null=True)
    streak_count = models.PositiveIntegerField(default=0)

    def update_streak(self):
        today = date.today()
        if self.last_completed_date:
            if today - self.last_completed_date == timedelta(days=1):
                self.streak_count += 1
            elif today > self.last_completed_date:
                self.streak_count = 1
        else:
            self.streak_count = 1
        self.last_completed_date = today
        self.is_completed_today = True
        self.save()

    def __str__(self):
        return self.name
