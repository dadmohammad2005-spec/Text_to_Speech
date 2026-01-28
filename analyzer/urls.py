from django.urls import path
from . import views

urlpatterns = [
    # 'upload/' ko hata kar khali '' chor dein
    path('', views.upload_resume, name='upload_resume'), 
]