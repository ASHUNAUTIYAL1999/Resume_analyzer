from django.urls import path
from .views import ResumeAPIView,perticulerresume,JobMatchAPIView,ResumeAnalysisDetailAPIView

urlpatterns = [
    path("resumes/",ResumeAPIView.as_view()),
    path('resumes/<int:id>/',perticulerresume.as_view()),
    path('resumes/job-match/',JobMatchAPIView.as_view()),
    path('resumes/analysis/<int:resume_id>/',ResumeAnalysisDetailAPIView.as_view()),
]
