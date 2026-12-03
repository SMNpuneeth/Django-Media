from django.db import models

# Create your models here.
class youtube(models.Model):
    title = models.TextField()
    audio = models.FileField(upload_to='audios/')
    video = models.FileField(upload_to='videos/')
    image = models.FileField(upload_to='images/')