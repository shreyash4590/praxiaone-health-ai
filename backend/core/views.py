from django.contrib.auth.models import User
from django.utils import timezone
from rest_framework.views import APIView
from rest_framework.response import Response
from .services import week_start_for, summarize_week
from .models import Recommendation, Appointment
from .serializers import RecommendationSerializer, AppointmentSerializer

class WeeklyGoalCurrent(APIView):
    def get(self, request):
        ws = week_start_for(timezone.now())

        # 👇 TEMP DEMO USER (IMPORTANT)
        user, _ = User.objects.get_or_create(username="demo")

        snap = summarize_week(user, ws)

        return Response({
            "week_start": str(ws),
            "goal_minutes": snap.goal_minutes,
            "total_minutes": snap.total_minutes,
            "progress_pct": snap.progress_pct,
            "remaining_minutes": snap.remaining_minutes,
        })

class Recommendations(APIView):
    def get(self, request):
        ws = week_start_for(timezone.now())
        qs = Recommendation.objects.filter(user=request.user, week_start=ws)
        return Response(RecommendationSerializer(qs, many=True).data)

class UpcomingAppointments(APIView):
    def get(self, request):
        qs = Appointment.objects.filter(user=request.user).order_by("starts_at")[:5]
        return Response(AppointmentSerializer(qs, many=True).data)



from rest_framework.views import APIView
from rest_framework.response import Response


class AgentRun(APIView):
    def post(self, request):
        query = request.data.get("query", "")

        # Simulated tool output (allowlisted backend logic)
        tool_output = {
            "weekly_progress": "30%",
            "status": "on track"
        }

        # Grounded response (based on tool output)
        answer = (
            f"Based on your activity, you have completed "
            f"{tool_output['weekly_progress']} of your weekly goal "
            f"and you are {tool_output['status']}."
        )

        return Response({
            "query": query,
            "answer": answer,
            "source": "weekly_goal_service"
        })
