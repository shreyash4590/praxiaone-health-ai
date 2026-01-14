from django.urls import path
from .views import WeeklyGoalCurrent, Recommendations, UpcomingAppointments, AgentRun

urlpatterns = [
    path("goals/weekly/current/", WeeklyGoalCurrent.as_view()),
    path("recommendations/", Recommendations.as_view()),
    path("appointments/upcoming/", UpcomingAppointments.as_view()),
    path("agent/run/", AgentRun.as_view()),
]
