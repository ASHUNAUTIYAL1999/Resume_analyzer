from django.shortcuts import render
from .models import Resume,ResumeAnalysis
from .serializers import ResumeSerializer,ResumeAnalysisSerializer ,JobMatchResultSerializer,JobMatchSerializer,ResumeAnalysisModelSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser,FormParser
from django.shortcuts import get_object_or_404
import json
from .services import extract_resume_text,analyze_resume_with_ai,match_resume_with_job

class ResumeAPIView(APIView):
    parser_classes = [MultiPartParser,FormParser]
    def get(self,request):
        detail=Resume.objects.all()
        serializer=ResumeSerializer(detail,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer=ResumeSerializer(data=request.data)
        if serializer.is_valid():
            resume=serializer.save()
            text= extract_resume_text(resume.resume_file.path)
            analysis = analyze_resume_with_ai(text)
            analysis_serializer=ResumeAnalysisSerializer(data=analysis)
            analysis_serializer.is_valid(raise_exception=True)
            ResumeAnalysis.objects.create(
                resume=resume,
                ats_score=analysis_serializer.validated_data['ats_score'],
                strength=analysis_serializer.validated_data['strength'],
                missin_skills=analysis_serializer.validated_data['missing_skills'],
                suggestions=analysis_serializer.validated_data['suggestions']
            )
            return Response({"resume_id":resume.id,
                             "analysis": analysis_serializer.data})
        return Response(serializer.errors)
    
class perticulerresume(APIView):
    def get(self,request,id):
        detail= get_object_or_404(Resume,id=id)
        serializer=ResumeSerializer(detail)
        return Response(serializer.data)
    
class JobMatchAPIView(APIView):

    def post(self,request):
        serializer=JobMatchSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        resume=Resume.objects.get(id=serializer.validated_data['resume_id'])
        text=extract_resume_text(resume.resume_file.path)
        analysis=match_resume_with_job(text,serializer.validated_data["job_description"])
        new=JobMatchResultSerializer(data=analysis)
        new.is_valid(raise_exception=True)
        return Response(new.data)

class ResumeAnalysisDetailAPIView(APIView):
    def get(self,request,resume_id):
        analysis=get_object_or_404(
            ResumeAnalysis,resume_id=resume_id
        )
        serializer=ResumeAnalysisModelSerializer(analysis)
        return Response(serializer.data)