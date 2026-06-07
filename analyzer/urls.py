from django.urls import path
from .views import ResumeAPIView,perticulerresume

urlpatterns = [
    path("resumes/",ResumeAPIView.as_view()),
    path('resumes/<int:id>/',perticulerresume.as_view()),
]
