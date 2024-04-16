from django import forms
 
from app.zoila.models import Article

class ArticleModelForm(forms.ModelForm):

    class Meta:
        model = Article
        fields = '__all__'
