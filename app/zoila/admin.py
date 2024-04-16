from django.contrib import admin

from app.commons.admin import ModelBaseAdmin
from app.zoila.forms import ArticleModelForm

# Register your models here. 
from .models import Article
 

@admin.register(Article)
class ArticleAdmin(ModelBaseAdmin):
    exclude = ('slug', )
    form = ArticleModelForm