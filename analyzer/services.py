from pypdf import PdfReader
import os
import json
from openai import OpenAI
client=OpenAI(
    api_key= os.getenv("OPENAI_API_KEY")
)
def extract_resume_text(pdf_path):
    reader=PdfReader(pdf_path)
    text=''

    for page in reader.pages:
        text += page.extract_text()

    return text

def analyze_resume_with_ai(resume_text):
    prompt = f"""
    You are a senior technical recruiter.
    Analyze the following resume.
    Return ONLY valid JSON.

    Format:
    {{"ats_score":0,
    "strength": [],
    "missing_skills":[],
    "suggestions":[]
    }}

    Resume:

    {resume_text}
    """

    response=client.responses.create(
        model='gpt-5',
        input=prompt
    )
    return json.loads(response.output_text)

def match_resume_with_job(resume_text,job_description):
    prompt=f"""
    You are a senior technical recruiter.
    Compare the resume with the job description.
    Return only valid JSON.

    Required format:

    {{
    "match_score": 0,
    "matching_skills": [],
    "missing_skills": [],
    "recommendations": []
    }}
    
    Resume:{resume_text}
    Job Description: {job_description}
    """

    response=client.responses.create(
        model="gpt-5",
        input=prompt
    )

    return json.loads(response.output_text)