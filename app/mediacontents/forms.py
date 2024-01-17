from django import forms
from django.db.models import Q, F
from .models import (Theme, Webinar, WebinarFAQ, WebinarRegister, WebinarDetail, MediaContentJournalistPhoto,
                     MediaContentJournalistVideo, MediaContentContact, MediaContentJournalistSpokesman,
                     MediaContentJournalistSpokesmanImage, New, EventInformation, EventProgramDaySchedule,
                     WebinarDetailTagging, WebinarRegisterTaggingFirst, WebinarRegisterTaggingSecond,
                     EventInformationTagging, EventInformationTaggingFirst, EventInformationTaggingSecond,
                     ContentTextFirstNew, ContentTextSecondNew,
                     ContentGalleryFirstNew, ContentGallerySecondNew, ContentTextThirdNew,
                     ContentTextFourthNew, ContentImageNew, ContentVideoNew, ContentTextImageFirstNew,
                     ContentTextImageSecondNew, ContentImageTextNew, ContentGalleryThirdNew,
                     ContentGalleryFourthNew, ContentTextFifthNew, ContentGalleryFifthNew,
                     ContentTextSixthNew, ContentTextSeventhNew, ContentMediaFirstNew, Event
                     )
from app.commons.fields import ModelLinkWidget, ModelLinkNewWindowsWidget
from multiupload.fields import MultiMediaField
from django.urls import reverse
from app.commons.supports import get_template_fields
from app.cms.models import Home
from app.commons.constants import EVENT, WEBINAR, ACTIVE


class MediaContentForm(forms.ModelForm):
    seo_url = forms.SlugField(
        label=u'URL pestaña Noticia',
        max_length=200
    )

    seo_title = forms.CharField(
        label=u'Nombre de la pestaña Noticia',
        max_length=60,
    )

    seo_url_v2 = forms.SlugField(
        label=u'URL pestaña Periodista',
        max_length=200
    )

    seo_title_v2 = forms.CharField(
        label=u'Nombre de la pestaña Periodista',
        max_length=60,
    )


class EventForm(forms.ModelForm):
    theme = forms.ModelChoiceField(
        queryset=Theme.objects.filter(event=True),
        label=u'Tema',
        widget=forms.Select(),
        required=True
    )

    def clean_is_active(self):
        is_active = self.cleaned_data.get('is_active')
        instance = self.instance
        if is_active != ACTIVE and instance.id:
            home = Home.objects.filter(type_one=EVENT, event_document_one_event=instance.id)
            if len(home) > 0:
                event = Event.objects.filter(~Q(id=instance.id), is_active=ACTIVE).last()
                home.update(event_document_one_event=event.id)

            home = Home.objects.filter(type_two=EVENT, event_document_two_event=instance.id)
            if len(home) > 0:
                event = Event.objects.filter(~Q(id=instance.id), is_active=ACTIVE).last()
                home.update(event_document_two_event=event.id)

        return is_active

    class Meta:
        model = Event
        fields = '__all__'


class EventProgramDayScheduleForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(EventProgramDayScheduleForm, self).__init__(*args, **kwargs)
        if self.instance.id is not None:
            self.fields['code'].widget = ModelLinkWidget(f'{str(self.instance.id).zfill(4)}')
        else:
            self.fields['code'].widget = ModelLinkWidget('-')

    code = forms.CharField(
        label=u'Código',
        required=False
    )

    class Meta:
        model = EventProgramDaySchedule
        fields = "__all__"


class EventInformationForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(EventInformationForm, self).__init__(*args, **kwargs)
        self.fields['tagging_input'].widget.attrs['class'] = 'tagging_show'
        self.fields['tagging'].widget.attrs['class'] = 'tagging_hide'

        self.fields['tagging_first_input'].widget.attrs['class'] = 'tagging_show'
        self.fields['tagging_benefit'].widget.attrs['class'] = 'tagging_hide'

        self.fields['tagging_second_input'].widget.attrs['class'] = 'tagging_show'
        self.fields['tagging_structure'].widget.attrs['class'] = 'tagging_hide'

        self.fields[
            'tagging_second_input'].help_text = f'Apretar Enter Para Ingresar Información.'
        self.fields[
            'tagging_first_input'].help_text = f'Apretar Enter Para Ingresar Información.'
        self.fields[
            'tagging_input'].help_text = f'<br/>Apretar Enter Para Ingresar Información.'

        instance = self.instance
        if instance.id:
            second = EventInformationTaggingSecond.objects.filter(event=self.instance.event).values_list('name',
                                                                                                         flat=True)
            self.initial['tagging_structure'] = '|'.join(second)

            first = EventInformationTaggingFirst.objects.filter(event=self.instance.event).values_list('name',
                                                                                                       flat=True)
            self.initial['tagging_benefit'] = '|'.join(first)

            tagging = EventInformationTagging.objects.filter(event=self.instance.event).values_list('name', flat=True)
            self.initial['tagging'] = '|'.join(tagging)

    @staticmethod
    def tagging_second_input_method(self):
        tagging = self.cleaned_data.get('tagging_structure')

        for tg in tagging.split('|'):
            category = EventInformationTaggingSecond.objects.filter(event=self.instance.event, name=tg)
            if len(category) == 0:
                EventInformationTaggingSecond.objects.create(event=self.instance.event, name=tg)

        EventInformationTaggingSecond.objects.filter(~Q(name__in=tagging.split('|')),
                                                     event=self.instance.event).delete()
        return tagging

    # def clean_tagging_second_input(self):
    #     return self.tagging_second_input_method(self) if self.instance.event else ""

    @staticmethod
    def tagging_first_input_method(self):
        tagging = self.cleaned_data.get('tagging_benefit')

        for tg in tagging.split('|'):
            category = EventInformationTaggingFirst.objects.filter(event=self.instance.event, name=tg)
            if len(category) == 0:
                EventInformationTaggingFirst.objects.create(event=self.instance.event, name=tg)

        EventInformationTaggingFirst.objects.filter(~Q(name__in=tagging.split('|')), event=self.instance.event).delete()
        return tagging

    # def clean_tagging_first_input(self):
    #     return self.tagging_first_input_method(self) if self.instance.event else ""

    @staticmethod
    def tagging_input_method(self):
        tagging = self.cleaned_data.get('tagging')
        for tg in tagging.split('|'):
            category = EventInformationTagging.objects.filter(event=self.instance.event, name=tg)
            if len(category) == 0:
                EventInformationTagging.objects.create(event=self.instance.event, name=tg)

        EventInformationTagging.objects.filter(~Q(name__in=tagging.split('|')), event=self.instance.event).delete()
        return tagging

    def clean_tagging_input(self):
        tagging = self.cleaned_data.get('tagging')

        if len(tagging.split('|')) == 30:
            raise forms.ValidationError('No puede agregar mas de 30 elementos ')

        return tagging

    def save(self, commit=True):
        instance = super(EventInformationForm, self).save(commit=False)
        instance.save()

        self.tagging_input_method(self)
        self.tagging_first_input_method(self)
        self.tagging_second_input_method(self)

        return instance

    tagging_input = forms.CharField(
        label=u'Dirigido a',
        required=False,
        help_text=u'Apretar Enter Para Ingresar Información'
    )

    tagging_first_input = forms.CharField(
        label=u'Beneficios - Viñetas',
        required=False,
        help_text=u'Apretar Enter Para Ingresar Información'
    )

    tagging_second_input = forms.CharField(
        label=u'Estructura - Viñetas',
        required=False,
        help_text=u'Apretar Enter Para Ingresar Información'
    )

    class Meta:
        model = EventInformation
        fields = "__all__"


class EventRegisterForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(EventRegisterForm, self).__init__(*args, **kwargs)
        if self.instance.id is not None:
            self.fields['code'].widget = ModelLinkWidget(f'{str(self.instance.id).zfill(4)}')
        else:
            self.fields['code'].widget = ModelLinkWidget('-')

    code = forms.CharField(
        label=u'Código',
        required=False
    )

    class Meta:
        model = Webinar
        fields = "__all__"


class NewForm(forms.ModelForm):

    def save(self, commit=True):
        instance = super(NewForm, self).save(commit=False)
        template_list = get_template_fields(instance, None)

        text_content_first = ContentTextFirstNew
        gallery_content_first = ContentGalleryFirstNew
        text_image_first = ContentTextImageFirstNew
        text_content_second = ContentTextSecondNew
        gallery_content_second = ContentGallerySecondNew
        image_text_content = ContentImageTextNew
        text_image_second = ContentTextImageSecondNew
        text_content_third = ContentTextThirdNew
        gallery_content_third = ContentGalleryThirdNew
        text_content_fourth = ContentTextFourthNew
        gallery_content_fourth = ContentGalleryFourthNew
        text_content_fifth = ContentTextFifthNew
        gallery_content_fifth = ContentGalleryFifthNew
        text_content_sixth = ContentTextSixthNew
        text_content_seventh = ContentTextSeventhNew

        template_list_to_delete = {
            'text_content_first': text_content_first,
            'gallery_content_first': gallery_content_first,
            'text_image_first': text_image_first,
            'text_content_second': text_content_second,
            'gallery_content_second': gallery_content_second,
            'image_text_content': image_text_content,
            'text_image_second': text_image_second,
            'text_content_third': text_content_third,
            'gallery_content_third': gallery_content_third,
            'text_content_fourth': text_content_fourth,
            'gallery_content_fourth': gallery_content_fourth,
            'text_content_fifth': text_content_fifth,
            'gallery_content_fifth': gallery_content_fifth,
            'text_content_sixth': text_content_sixth,
            'text_content_seventh': text_content_seventh,
        }
        instance.save()

        for key, value in template_list_to_delete.items():
            if key not in template_list:
                value.objects.filter(news_id=instance.id).delete()

        return instance

    def clean_my_order(self):
        my_order = self.cleaned_data.get('my_order')
        instance = self.instance
        process = True
        qfilter = Q(id__isnull=False)

        if instance.id is not None:
            qfilter.add(~Q(id=self.instance.id, ), qfilter.connector)
            if instance.my_order == my_order:
                process = False

        temp_new = list()
        if my_order and process:
            for num in range(int(my_order), 4):
                temp_obj = self._meta.model.objects.filter(qfilter, ~Q(id__in=temp_new, ), my_order=num)
                if temp_obj.exists():
                    temp_obj_id = temp_obj.last().id
                    if num == 3:
                        temp_obj.update(my_order=None)
                    else:
                        self._meta.model.objects.filter(qfilter, ~Q(id__in=temp_new, ), my_order=num).update(
                            my_order=num + 1)
                    temp_new.append(temp_obj_id)

        return my_order

    class Meta:
        model = New
        fields = "__all__"


class ThemeForms(forms.ModelForm):

    def clean_name(self):
        name = self.cleaned_data.get('name')
        qfilter = Q(id__isnull=False)
        if self.instance is not None:
            qfilter.add(~Q(id=self.instance.id, ), qfilter.connector)

        type_value = self._meta.model.objects.filter(qfilter, name=name)
        if len(type_value) > 0:
            raise forms.ValidationError('Error: El tema ingresado ya existe')
        return name

    class Meta:
        model = Theme
        fields = "__all__"


class WebinarForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(WebinarForm, self).__init__(*args, **kwargs)
        if self.instance.id is not None:
            self.fields['code'].widget = ModelLinkWidget(f'{str(self.instance.id).zfill(4)}')
        else:
            self.fields['code'].widget = ModelLinkWidget('-')

    def clean_is_active(self):
        is_active = self.cleaned_data.get('is_active')
        instance = self.instance
        if is_active != ACTIVE and instance.id:
            home = Home.objects.filter(type_one=WEBINAR, event_document_one_event=instance.id)
            if len(home) > 0:
                event = Webinar.objects.filter(~Q(id=instance.id), is_active=ACTIVE).last()
                home.update(event_document_one_event=event.id)

            home = Home.objects.filter(type_two=WEBINAR, event_document_two_event=instance.id)
            if len(home) > 0:
                event = Webinar.objects.filter(~Q(id=instance.id), is_active=ACTIVE).last()
                home.update(event_document_two_event=event.id)

        return is_active

    code = forms.CharField(
        label=u'Código',
        required=False
    )

    theme = forms.ModelChoiceField(
        queryset=Theme.objects.filter(webinar=True),
        label=u'Tema',
        widget=forms.Select(),
        required=True
    )

    class Meta:
        model = Webinar
        fields = "__all__"


class WebinarFAQForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(WebinarFAQForm, self).__init__(*args, **kwargs)
        if self.instance.id is not None:
            self.fields['code'].widget = ModelLinkWidget(f'{str(self.instance.id).zfill(4)}')
        else:
            self.fields['code'].widget = ModelLinkWidget('-')

    code = forms.CharField(
        label=u'Código',
        required=False
    )

    class Meta:
        model = WebinarFAQ
        fields = "__all__"


class WebinarDetailForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(WebinarDetailForm, self).__init__(*args, **kwargs)
        self.fields['tagging_input'].widget.attrs['class'] = 'tagging_show'
        self.fields['tagging'].widget.attrs['class'] = 'tagging_hide'

        self.fields[
            'tagging_input'].help_text = f'<br/>Apretar Enter Para Ingresar Información.'

        instance = self.instance
        if instance.id:
            group = WebinarDetailTagging.objects.filter(webinar=self.instance.webinar).values_list('name', flat=True)
            self.initial['tagging'] = '|'.join(group)

    @staticmethod
    def tagging_input_method(self):
        tagging = self.cleaned_data.get('tagging')

        for tg in tagging.split('|'):
            category = WebinarDetailTagging.objects.filter(name=tg, webinar=self.instance.webinar)
            if len(category) == 0:
                WebinarDetailTagging.objects.create(name=tg, webinar=self.instance.webinar)

        WebinarDetailTagging.objects.filter(~Q(name__in=tagging.split('|')), webinar=self.instance.webinar).delete()
        return tagging

    tagging_input = forms.CharField(
        label=u'Dirigido a',
        required=False,
        help_text=u'Apretar Enter Para Ingresar Información'
    )

    def save(self, commit=True):
        instance = super(WebinarDetailForm, self).save(commit=False)
        instance.save()

        self.tagging_input_method(self)

        return instance

    class Meta:
        model = WebinarDetail
        fields = "__all__"


class WebinarRegisterForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(WebinarRegisterForm, self).__init__(*args, **kwargs)
        self.fields['tagging_first_input'].widget.attrs['class'] = 'tagging_show'
        self.fields['tagging_first'].widget.attrs['class'] = 'tagging_hide'
        self.fields['tagging_second_input'].widget.attrs['class'] = 'tagging_show'
        self.fields['tagging_second'].widget.attrs['class'] = 'tagging_hide'

        self.fields[
            'tagging_first_input'].help_text = f'Apretar Enter Para Ingresar Información.'
        self.fields[
            'tagging_second_input'].help_text = f'<br/>Apretar Enter Para Ingresar Información.'

        instance = self.instance
        if instance.id:
            category = WebinarRegisterTaggingFirst.objects.filter(webinar=self.instance.webinar).values_list('name', flat=True)
            self.initial['tagging_first'] = '|'.join(category)

            group = WebinarRegisterTaggingSecond.objects.filter(webinar=self.instance.webinar).values_list('name', flat=True)
            self.initial['tagging_second'] = '|'.join(group)

    @staticmethod
    def tagging_first_input_method(self):
        tagging = self.cleaned_data.get('tagging_first')

        for tg in tagging.split('|'):
            category = WebinarRegisterTaggingFirst.objects.filter(name=tg, webinar=self.instance.webinar)
            if len(category) == 0:
                WebinarRegisterTaggingFirst.objects.create(name=tg, webinar=self.instance.webinar)

        WebinarRegisterTaggingFirst.objects.filter(~Q(name__in=tagging.split('|')), webinar=self.instance.webinar).delete()
        return tagging

    @staticmethod
    def tagging_second_input_method(self):
        tagging = self.cleaned_data.get('tagging_second')

        for tg in tagging.split('|'):
            category = WebinarRegisterTaggingSecond.objects.filter(name=tg, webinar=self.instance.webinar)
            if len(category) == 0:
                WebinarRegisterTaggingSecond.objects.create(name=tg, webinar=self.instance.webinar)

        WebinarRegisterTaggingSecond.objects.filter(~Q(name__in=tagging.split('|')), webinar=self.instance.webinar).delete()
        return tagging

    def save(self, commit=True):
        instance = super(WebinarRegisterForm, self).save(commit=False)
        instance.save()

        self.tagging_second_input_method(self)
        self.tagging_first_input_method(self)

        return instance

    tagging_first_input = forms.CharField(
        label=u'Sección 1 - Viñetas',
        required=False,
        help_text=u'Apretar Enter Para Ingresar Información'
    )

    tagging_second_input = forms.CharField(
        label=u'Sección 2 - Viñetas',
        required=False,
        help_text=u'Apretar Enter Para Ingresar Información'
    )

    class Meta:
        model = WebinarRegister
        fields = "__all__"


class MediaContentJournalistPhotoForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(MediaContentJournalistPhotoForm, self).__init__(*args, **kwargs)
        if self.instance.id is not None:
            self.fields['code'].widget = ModelLinkWidget(f'{str(self.instance.my_order).zfill(4)}')
        else:
            self.fields['code'].widget = ModelLinkWidget('-')

    code = forms.CharField(
        label=u'Código',
        required=False
    )

    class Meta:
        model = MediaContentJournalistPhoto
        fields = "__all__"


class MediaContentJournalistVideoForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(MediaContentJournalistVideoForm, self).__init__(*args, **kwargs)
        if self.instance.id is not None:
            self.fields['code'].widget = ModelLinkWidget(f'{str(self.instance.my_order).zfill(4)}')
        else:
            self.fields['code'].widget = ModelLinkWidget('-')

    code = forms.CharField(
        label=u'Código',
        required=False
    )

    class Meta:
        model = MediaContentJournalistVideo
        fields = "__all__"


class MediaContentContactForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(MediaContentContactForm, self).__init__(*args, **kwargs)
        if self.instance.id is not None:
            self.fields['code'].widget = ModelLinkWidget(f'{str(self.instance.my_order).zfill(4)}')
        else:
            self.fields['code'].widget = ModelLinkWidget('-')

    code = forms.CharField(
        label=u'Código',
        required=False
    )

    class Meta:
        model = MediaContentContact
        fields = "__all__"


class MediaContentJournalistSpokesmanForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(MediaContentJournalistSpokesmanForm, self).__init__(*args, **kwargs)
        if self.instance.id is not None:
            images = self.instance.mediacontentjournalistspokesmanimage_set.all()
            self.fields['img_selector'].widget = ModelLinkNewWindowsWidget(images)
            self.fields['img_selector'].required = False

    img_selector = MultiMediaField(
        label=u'Seleccionar Imagenes',
        min_num=1,
        max_num=5,
        max_file_size=350 * 330 * 5,
        help_text=u'El ancho debe ser 350px y la altura 330px, los formatos permitidos son JPG Y PNG',
        media_type='image'  # 'audio', 'video' or 'image'
    )

    def save(self, commit=False):
        instance = super(MediaContentJournalistSpokesmanForm, self).save(commit=False)
        instance.save()

        img_selector = self.cleaned_data.get('img_selector')
        for each in img_selector:
            MediaContentJournalistSpokesmanImage.objects.create(
                journalist=instance,
                image=each
            )

        return instance

    class Meta:
        model = MediaContentJournalistSpokesman
        fields = "__all__"
