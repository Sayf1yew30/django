from django.db import models

# Create your models here.
class POST(models.Model):
    sarlavha = models.CharField(max_length=200)
    matn = models.TextField()
    rasm = models.ImageField(upload_to='postlar', blank=True,null=True)
    yaratilgan_vaqt = models.DateTimeField(auto_now_add=True)

    

    def __str__(self):
        return self.sarlavha
