from django.shortcuts import render
from django.views.generic.base import TemplateView
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import StudyGoal, StudyRecord
from django.utils import timezone
from datetime import timedelta
from .models import StudyGoal
from decimal import Decimal




# Create your views here.
class IndexView(TemplateView):
    template_name = 'study/index.html'


def start_view(request):
    return render(request, "start.html")



@login_required
def index(request):
    return render(request, 'index.html')
@login_required
def study_list_view(request):
    today = timezone.now().date()
    start_week = today - timedelta(days=today.weekday())  # 月曜日
    end_week = start_week + timedelta(days=7)

    # 今週の学習記録
    records = StudyRecord.objects.filter(
        user=request.user,
        created_at__date__gte=start_week,
        created_at__date__lt=end_week
    )

    # 目標
    goals = StudyGoal.objects.filter(user=request.user)

    # 進捗計算
    progress = {}
    for goal in goals:
        total_time = sum(r.study_time for r in records if r.subject == goal.subject)
        progress[goal.subject] = {
            "target": goal.weekly_target,
            "actual": total_time,
            "rate": int(total_time / goal.weekly_target * 100) if goal.weekly_target else 0
        }

    
    if request.method == 'POST':
        subject = request.POST.get('subject')
        study_time = request.POST.get('study_time')
        if study_time:  # 空文字チェック
            study_time = Decimal(study_time)
            note = request.POST.get('note')
            StudyRecord.objects.create(user=request.user, subject=subject, study_time=study_time, note=note)

        # ← redirect せずに同じページを再描画
        return render(request, 'study_list.html', {
            "goals": goals,
            "progress": progress,
            "records": records
        })
    return render(request, 'study_list.html', {
        "goals": goals,
        "progress": progress,
        "records": records
    })

@login_required
def set_goal_view(request):
    if request.method == 'POST':
        subject = request.POST.get('subject')
        weekly_target = request.POST.get('weekly_target')
        if weekly_target:
            weekly_target = Decimal(weekly_target)
            StudyGoal.objects.create(user=request.user, subject=subject, weekly_target=weekly_target)

        # ★ redirect せずに study_list_view と同じテンプレートを返す
        goals = StudyGoal.objects.filter(user=request.user)
        records = StudyRecord.objects.filter(user=request.user)
        progress = {}
        for goal in goals:
            total_time = sum(r.study_time for r in records if r.subject == goal.subject)
            progress[goal.subject] = {
                "target": goal.weekly_target,
                "actual": total_time,
                "rate": int(total_time / goal.weekly_target * 100) if goal.weekly_target else 0
            }

        return render(request, 'study_list.html', {
            "goals": goals,
            "progress": progress,
            "records": records
        })



