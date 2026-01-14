from dataclasses import dataclass
from datetime import timedelta, date, datetime
from django.utils import timezone
from django.conf import settings
from django.db.models import Sum
from .models import WeeklyExerciseGoal, ExerciseLog, RewardLedger, Recommendation

@dataclass
class GoalSnapshot:
    week_start: date
    goal_minutes: int
    total_minutes: int
    progress_pct: int
    remaining_minutes: int

def week_start_for(dt: datetime) -> date:
    local = timezone.localtime(dt).date()
    return local - timedelta(days=local.weekday())

def get_or_create_goal(user, ws: date):
    goal, _ = WeeklyExerciseGoal.objects.get_or_create(
        user=user, week_start=ws, defaults={"goal_minutes": 150}
    )
    return goal

def summarize_week(user, ws: date) -> GoalSnapshot:
    goal = get_or_create_goal(user, ws)
    total = ExerciseLog.objects.filter(
        user=user,
        occurred_at__date__gte=ws,
        occurred_at__date__lt=ws + timedelta(days=7),
        is_validated=True,
    ).aggregate(s=Sum("minutes"))["s"] or 0

    pct = int(round((total / goal.goal_minutes) * 100)) if goal.goal_minutes else 0
    pct = max(0, min(pct, 100))

    return GoalSnapshot(
        week_start=ws,
        goal_minutes=goal.goal_minutes,
        total_minutes=total,
        progress_pct=pct,
        remaining_minutes=max(goal.goal_minutes - total, 0),
    )
