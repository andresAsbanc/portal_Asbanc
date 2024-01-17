from django import forms
from .models import SEO
from django.db.models import Q


class ComplaintBookFileForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(ComplaintBookFileForm, self).__init__(*args, **kwargs)


class SEOForm(forms.ModelForm):

    def clean_origin(self):
        origin = self.cleaned_data.get('origin')

        qfilter = Q(id__isnull=False)
        if self.instance is not None:
            qfilter.add(~Q(id=self.instance.id, ), qfilter.connector)

        if self._meta.model.objects.filter(qfilter, origin=origin).exists():
            raise forms.ValidationError(u'No puede duplicar el SEO.')
        return origin

    def clean_seo_url(self):
        seo_url = self.cleaned_data.get('seo_url')

        qfilter = Q(id__isnull=False)
        if self.instance is not None:
            qfilter.add(~Q(id=self.instance.id, ), qfilter.connector)

        if self._meta.model.objects.filter(qfilter, origin=seo_url).exists():
            raise forms.ValidationError(u'No puede duplicar el URL.')
        return seo_url

    class Meta:
        model = SEO
        fields = '__all__'
