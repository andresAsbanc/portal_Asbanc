from django import forms
from .models import (Home, HomeBanner, Contact, OtherPages, OtherPagesReclamationsServiceDetail,
                     OtherPagesReclamationsService, GlossaryCategory, Glossary, FaqGroup, Faq, Question,
                     GlossaryStartWith)
from app.commons.fields import ModelLinkWidget, ModelLinkNewWindowsWidgetCustom
from app.mediacontents.models import Event, Webinar
from app.commons.constants import ACTIVE, EVENT
from app.stadisticts.models import ListBankingReports
from django.urls import reverse
from django.db.models import Q


class GlossaryForm(forms.ModelForm):

    def clean_term(self):
        term = self.cleaned_data.get('term')

        qfilter = Q(id__isnull=False)
        if self.instance is not None:
            qfilter.add(~Q(id=self.instance.id, ), qfilter.connector)

        type_value = self._meta.model.objects.filter(qfilter, term=term)
        if len(type_value) > 0:
            raise forms.ValidationError('El nombre ya existe.')

        start_with, created = GlossaryStartWith.objects.get_or_create(
            char=term[0].upper()
        )
        return term

    # def clean(self):
    #
    #     for form in self.forms:
    #         try:
    #             if form.cleaned_data:
    #                 if form.cleaned_data['DELETE']:
    #                     term = self.cleaned_data.get('term')
    #                     glossaly = Glossary.objects.filter(term=term)
    #                     if len(glossaly) <= 1:
    #                         GlossaryStartWith.objects.delete(
    #                             char=term[0].upper()
    #                         )
    #
    #         except AttributeError:
    #             pass

    class Meta:
        model = Glossary
        fields = "__all__"


class OtherPagesReclamationsServiceForm(forms.ModelForm):
    name = forms.CharField(
        label=u'Nombre'
    )

    class Meta:
        model = OtherPagesReclamationsService
        fields = "__all__"


class OtherPagesReclamationsServiceDetailForm(forms.ModelForm):
    name = forms.CharField(
        label=u'Nombre'
    )

    class Meta:
        model = OtherPagesReclamationsServiceDetail
        fields = "__all__"


class OtherPagesForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(OtherPagesForm, self).__init__(*args, **kwargs)
        self.fields['tagging_input'].widget.attrs['class'] = 'tagging_show'
        self.fields['tagging'].widget.attrs['class'] = 'tagging_hide'

        self.fields['tagging_first_input'].widget.attrs['class'] = 'tagging_show'
        self.fields['tagging_first'].widget.attrs['class'] = 'tagging_hide'

        self.fields[
            'tagging_first_input'].help_text = f'Apretar Enter Para Ingresar Información.'
        self.fields[
            'tagging_input'].help_text = f'<br/>Apretar Enter Para Ingresar Información.'

        instance = self.instance
        if instance.id:
            category = GlossaryCategory.objects.all().values_list('name', flat=True)
            self.initial['tagging_first'] = '|'.join(category)

            group = FaqGroup.objects.all().values_list('name', flat=True)
            self.initial['tagging'] = '|'.join(group)

    def clean_tagging_first_input(self):
        tagging_first = self.cleaned_data.get('tagging_first')

        for tagging in tagging_first.split('|'):
            category = GlossaryCategory.objects.filter(name=tagging)
            if len(category) == 0:
                GlossaryCategory.objects.create(name=tagging)

        glossary = Glossary.objects.filter(~Q(category__name__in=tagging_first.split('|')))

        if len(glossary) > 0:
            raise forms.ValidationError('No puede eliminar categorias asociadas a glosario.')

        GlossaryCategory.objects.filter(~Q(name__in=tagging_first.split('|'))).delete()
        return tagging_first

    def clean_tagging_input(self):
        tagging = self.cleaned_data.get('tagging')

        for tg in tagging.split('|'):
            category = FaqGroup.objects.filter(name=tg)
            if len(category) == 0:
                FaqGroup.objects.create(name=tg)

        faq = Question.objects.filter(~Q(group__name__in=tagging.split('|')))

        if len(faq) > 0:
            raise forms.ValidationError('No puede eliminar grupos asociadas a Preguntas Frecuentes.')
        FaqGroup.objects.filter(~Q(name__in=tagging.split('|'))).delete()
        return tagging

    tagging_input = forms.CharField(
        label=u'Grupos',
        required=False,
        help_text=u'Apretar Enter Para Ingresar Información'
    )

    tagging_first_input = forms.CharField(
        label=u'Categorias',
        required=False,
        help_text=u'Apretar Enter Para Ingresar Información'
    )

    class Meta:
        model = OtherPages
        fields = "__all__"


class ContactForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(ContactForm, self).__init__(*args, **kwargs)
        if self.instance.id is not None:
            self.fields['code'].widget = ModelLinkWidget(f'{str(self.instance.id).zfill(4)}')
            self.fields['origin_value'].widget = ModelLinkNewWindowsWidgetCustom(self.instance.get_origin_html)
        else:
            self.fields['code'].widget = ModelLinkWidget('-')
            self.fields['origin_value'].widget = ModelLinkWidget('-')

    code = forms.CharField(
        label=u'Código',
        required=False
    )

    origin_value = forms.CharField(
        label=u'Origen',
        required=False
    )

    class Meta:
        model = Contact
        fields = "__all__"


class HomeBannerForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(HomeBannerForm, self).__init__(*args, **kwargs)
        if self.instance.id is not None:
            self.fields['code'].widget = ModelLinkWidget(f'{str(self.instance.my_order).zfill(4)}')
        else:
            self.fields['code'].widget = ModelLinkWidget('-')

        self.fields['title'].widget = forms.TextInput(attrs={"style": 'width: 100px;'})
        self.fields['description'].widget = forms.TextInput(attrs={"style": 'width: 100px;'})
        self.fields['text_button'].widget = forms.TextInput(attrs={"style": 'width: 100px;'})

    code = forms.CharField(
        label=u'Código',
        required=False
    )

    class Meta:
        model = HomeBanner
        fields = "__all__"


class HomeForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(HomeForm, self).__init__(*args, **kwargs)
        instance = self.instance
        if instance.id is not None:
            if instance.type_one == EVENT:
                content_one = [(f.id, f'{str(f.id).zfill(4)} {f.title}') for f in
                               Event.objects.filter(is_active=ACTIVE)]
            else:
                content_one = [(f.id, f'{str(f.id).zfill(4)} {f.title}') for f in
                               Webinar.objects.filter(is_active=ACTIVE)]

            self.fields['event_document_one_event'].widget = forms.Select(choices=[('', '---------')] + content_one)
            self.initial['event_document_one_event'] = instance.event_document_one_event

            if instance.type_two == EVENT:
                content_two = [(f.id, f'{str(f.id).zfill(4)} {f.title}') for f in
                               Event.objects.filter(is_active=ACTIVE)]
            else:
                content_two = [(f.id, f'{str(f.id).zfill(4)} {f.title}') for f in
                               Webinar.objects.filter(is_active=ACTIVE)]

            self.fields['event_document_two_event'].widget = forms.Select(choices=[('', '---------')] + content_two)
            self.initial['event_document_two_event'] = instance.event_document_two_event

        else:
            self.fields['event_document_one_event'].widget = forms.Select(choices=[('', '---------')])
            self.fields['event_document_two_event'].widget = forms.Select(choices=[('', '---------')])

    banking_report = forms.ModelChoiceField(
        queryset=ListBankingReports.objects.filter(is_active=ACTIVE),
        label=u'Reciente informe bancario',
        required=True,
    )

    seo_url = forms.SlugField(
        label=u'URL',
        max_length=200
    )

    class Meta:
        model = Home
        fields = "__all__"
