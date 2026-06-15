from rest_framework import serializers
from .models import Resume,ResumeAnalysis

class ResumeSerializer(serializers.ModelSerializer):
    class Meta:
        model=Resume
        fields='__all__'

    def validate_resume_file(self,value):
        if not value.name.endswith(".pdf"):
            raise serializers.ValidationError(
                "only PDF files are allowed"
            )
        return value
    

class ResumeAnalysisSerializer(serializers.Serializer): 
    ats_score=serializers.IntegerField()
    strength= serializers.ListField(
        child= serializers.CharField()
    )
    missing_skills=serializers.ListField(
        child=serializers.CharField()
    )
    suggestions=serializers.ListField(
        child=serializers.CharField()
    )
    
class JobMatchSerializer(serializers.Serializer):
    resume_id=serializers.IntegerField()
    job_description=serializers.CharField()

class JobMatchResultSerializer(serializers.Serializer):
    match_score=serializers.IntegerField()
    matching_skills=serializers.ListField(child=serializers.CharField())
    missing_skills=serializers.ListField(child=serializers.CharField())
    recommendations= serializers.ListField(child=serializers.CharField())

class ResumeAnalysisModelSerializer(serializers.ModelSerializer):
    class Meta:
        model=ResumeAnalysis
        fields="__all__"