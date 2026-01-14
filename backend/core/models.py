from django.conf import settings
from django.db import models

class WeeklyExerciseGoal(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    week_start = models.DateField(db_index=True)
    goal_minutes = models.PositiveIntegerField()
    changed_midweek = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("user", "week_start")


class ExerciseLog(models.Model):
    ACTIVITY_TYPES = [
        ("walk","Walk"),
        ("run","Run"),
        ("bike","Bike"),
        ("strength","Strength"),
        ("yoga","Yoga"),
        ("swim","Swim"),
        ("other","Other"),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    activity_type = models.CharField(max_length=20, choices=ACTIVITY_TYPES)
    minutes = models.PositiveIntegerField()
    occurred_at = models.DateTimeField(db_index=True)
    is_validated = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)


class RewardLedger(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    week_start = models.DateField(db_index=True)
    points_earned = models.IntegerField(default=0)
    streak_days = models.IntegerField(default=0)
    goal_completed = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("user", "week_start")


class Appointment(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=120)
    starts_at = models.DateTimeField(db_index=True)
    location = models.CharField(max_length=200, blank=True, default="")
    kind = models.CharField(max_length=40, default="wellness")


class Recommendation(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    week_start = models.DateField(db_index=True)
    text = models.CharField(max_length=280)
    created_at = models.DateTimeField(auto_now_add=True)
