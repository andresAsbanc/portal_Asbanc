import os
from django.conf import settings
from django.contrib.auth import get_user_model
from rest_framework import serializers

from app.zoila.models import Article
 

User = get_user_model()
 

class ArticlesListSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()
    
    @classmethod
    def get_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image.url}' if obj.image else ''
    
    class Meta:
        model = Article
        fields = [
            "id",
            "title",
            "image",
            "summary",
            "link",
            "slug"
        ]
 
   