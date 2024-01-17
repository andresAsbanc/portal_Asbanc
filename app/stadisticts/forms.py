from django import forms
from .models import Rates, ListReports, ListBankingReports, BankingReports, TrimesterReports
from datetime import datetime
from app.commons.fields import ModelLinkWidget
from django.urls import reverse
from app.commons.constants import URL, VIDEO, IMAGE
from upload_validator import FileTypeValidator
from app.commons.validators import ImageDimensionsValidator
from django.db.models import Q

from app.commons.supports import get_virus_scan


class TrimesterReportsForms(forms.ModelForm):
    seo_url = forms.SlugField(
        label=u'URL',
        max_length=200
    )

    seo_title = forms.CharField(
        label=u'Nombre de la pestaña',
        max_length=60,
    )

    class Meta:
        model = TrimesterReports
        fields = "__all__"


class BankingReportsForms(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(BankingReportsForms, self).__init__(*args, **kwargs)
        self.initial['actualday'] = datetime.now()

    actualday = forms.DateField(
        label=u'Fecha Actual'
    )

    seo_url = forms.SlugField(
        label=u'URL',
        max_length=200
    )

    seo_title = forms.CharField(
        label=u'Nombre de la pestaña',
        max_length=60,
    )

    class Meta:
        model = BankingReports
        fields = '__all__'


class RateForms(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(RateForms, self).__init__(*args, **kwargs)
        self.initial['pastday'] = datetime.now()

    seo_url = forms.SlugField(
        label=u'URL',
        max_length=200
    )

    seo_title = forms.CharField(
        label=u'Nombre de la pestaña',
        max_length=60,
    )
    pastday = forms.DateField(
        label=u'Fecha Pasada'
    )

    class Meta:
        models = Rates
        fields = "__all__"


class ListReportForms(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(ListReportForms, self).__init__(*args, **kwargs)

    def clean_year(self):
        year = self.cleaned_data.get('year')
        if len(year) < 4:
            raise forms.ValidationError(u'El año debe tener almenos 4 numeros')
        elif not year.isdigit():
            raise forms.ValidationError(u'El año debe ser numerico')

        return year

    def clean_trimester(self):
        trimester = self.cleaned_data.get('trimester')
        year = self.cleaned_data.get('year')

        qfilter = Q(id__isnull=False)
        if self.instance is not None:
            qfilter.add(~Q(id=self.instance.id, ), qfilter.connector)

        if self._meta.model.objects.filter(qfilter, year=year, trimester=trimester).exists():
            raise forms.ValidationError(u'No puede duplicar el trimestre en el mismo año')
        return trimester

    class Meta:
        models = ListReports
        fields = "__all__"


class ListBankingReportsForms(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(ListBankingReportsForms, self).__init__(*args, **kwargs)
        self.initial['actualday'] = datetime.now()
        if self.instance.id is not None:
            self.fields['code'].widget = ModelLinkWidget(f'{str(self.instance.id).zfill(4)}')
        else:
            self.fields['code'].widget = ModelLinkWidget('-')

    def clean_url(self):
        url = self.cleaned_data.get('url')
        type_value = self.cleaned_data.get('type')
        if type_value == URL and url in ['', None]:
            raise forms.ValidationError(u'Este campo no puede estar vació.')
        elif type_value in (VIDEO, IMAGE) and url != '':
            url = ''

        return url

    def clean_file(self):
        file = self.cleaned_data.get('file')
        type_value = self.cleaned_data.get('type')
        allowed_types = ''
        # get_virus_scan(input_file=file)

        if type_value == IMAGE:
            allowed_types = ['image/jpeg', 'image/png']
        elif type_value == VIDEO:
            allowed_types = ['video/mp4']

        if file in ['', None] and allowed_types != '':
            raise forms.ValidationError('Este campo no puede estar vació.')
        elif allowed_types != '':
            file_validator = FileTypeValidator(allowed_types=allowed_types)
            file_validator(file)
            if type_value == IMAGE:
                file_resolution = ImageDimensionsValidator(width=1240, height=630)
                file_resolution(file)

        elif allowed_types == '' and file is None:
            file = None
        return file

    code = forms.CharField(
        label=u'Código',
        required=False
    )

    actualday = forms.DateField(
        label=u'Fecha Actual'
    )

    class Meta:
        model = ListBankingReports
        fields = "__all__"


class ListBankingReportsInlineForms(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(ListBankingReportsInlineForms, self).__init__(*args, **kwargs)
        if self.instance.id is not None:
            self.fields['hyper_link'].widget = ModelLinkWidget(
                f'<a href="{reverse("admin:stadisticts_listbankingreports_change", args=(self.instance.id,))}">Ver Detalle</a>')
        else:
            self.fields['hyper_link'].widget = ModelLinkWidget('-')

    hyper_link = forms.CharField(
        required=False,
        label=u'Evento'
    )

    class Meta:
        model = ListBankingReports
        fields = "__all__"
