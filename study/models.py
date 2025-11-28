from django.db import models
from django.contrib.auth.models import User

from django.conf import settings
from django.db import models

class StudyGoal(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    weekly_target = models.DecimalField(max_digits=4, decimal_places=1)  # 時間単位 (例: 1.5時間)
    created_at = models.DateTimeField(auto_now_add=True)

class StudyRecord(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    study_time = models.DecimalField(max_digits=4, decimal_places=1)  # 時間単位
    note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)