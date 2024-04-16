from django import forms

from app.foro.models import Post


class PostModelForm(forms.ModelForm):
    body = forms.CharField(widget=forms.Textarea)

    class Meta:
        model = Post
        fields = '__all__'
