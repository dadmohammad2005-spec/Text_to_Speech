
from django.shortcuts import render
from .models import Resume
from pdfminer.high_level import extract_text
import os

def calculate_score(resume_text, job_description):
    resume_text = resume_text.lower()
    # Skills ko comma se alag kar ke list banayein
    keywords = [word.strip().lower() for word in job_description.split(',') if word.strip()]
    
    found_keywords = [word for word in keywords if word in resume_text]
    
    if keywords:
        score = (len(found_keywords) / len(keywords)) * 100
    else:
        score = 0
    return round(score, 2), found_keywords

def upload_resume(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        job_desc = request.POST.get('job_description') # HTML se JD le rahe hain
        file = request.FILES.get('resume')
        
        # Database mein save karein
        obj = Resume.objects.create(user_name=name, resume_file=file)
        
        try:
            # Text extract karein
            resume_text = extract_text(obj.resume_file.path)
            
            # Score nikaalein
            score, matched_skills = calculate_score(resume_text, job_desc)
            
            context = {
                'message': 'Analysis Successful!',
                'score': score,
                'matched': matched_skills,
                'extracted_text': resume_text[:1000] # Pehle 1000 characters
            }
        except Exception as e:
            context = {'message': f'Error: {str(e)}'}
            
        return render(request, 'upload.html', context)
    
    return render(request, 'upload.html')