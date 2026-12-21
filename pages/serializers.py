from rest_framework import serializers
from .models import POST

class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = POST
        fields = ['id','sarlavha','matn', 'yaratilgan_vaqt']