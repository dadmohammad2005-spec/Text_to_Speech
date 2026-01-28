# from django.db import models

# # Create your models here.
from django.db import models

class Resume(models.Model):
    user_name = models.CharField(max_length=100)
    resume_file = models.FileField(upload_to='resumes/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user_name



