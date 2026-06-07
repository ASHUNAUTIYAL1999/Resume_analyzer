from django.shortcuts import render
from .models import Resume
from .serializers import ResumeSerializer,ResumeAnalysisSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser,FormParser
from django.shortcuts import get_object_or_404
import json
from .services import extract_resume_text,analyze_resume_with_ai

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
            return Response({"resume_id":resume.id,
                             "analysis": analysis_serializer.data})
        return Response(serializer.errors)
    
class perticulerresume(APIView):
    def get(self,request,id):
        detail= get_object_or_404(Resume,id=id)
        serializer=ResumeSerializer(detail)
        return Response(serializer.data)