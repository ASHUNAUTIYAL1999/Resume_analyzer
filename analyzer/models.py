from django.db import models

# Create your models here.
class Resume(models.Model):
    name = models.CharField(max_length=255)
    resume_file = models.FileField(upload_to='resumes/')
    uploaded_at= models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class ResumeAnalysis(models.Model):
    resume=models.OneToOneField(Resume,on_delete=models.CASCADE,related_name="analysis")
    ats_score=models.IntegerField()
    strength=models.JSONField()
    missin_skills=models.JSONField()
    suggestions=models.JSONField()
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Analysis{self.resume.id}"
