from django import forms
from .models import (Types, Services, Contacts, ContentVideoText, ContentTextVideo,
                     ContentImageServices, ContentVideoServices,
                     ContentImageTextServices,
                     ContentTextFirstServices, ContentTextSecondServices, ContentTextThirdServices,
                     ContentTextFourthServices, ContentTextFifthServices, ContentTextSixthServices,
                     ContentTextSeventhServices, ContentGalleryFirstServices,
                     ContentGallerySecondServices, ContentGalleryThirdServices,
                     ContentGalleryFourthServices, ContentGalleryFifthServices,
                     ContentTextImageFirstServices, ContentTextImageSecondServices
                     )
from django.db.models import Count, Q, F
from app.commons.fields import ModelLinkWidget
from datetime import datetime
from app.commons.constants import URL, LOCAL
from app.commons.supports import get_template_fields


class ContentVideoTextForm(forms.ModelForm):

    def clean_url(self):
        url = self.cleaned_data.get('url')
        type_content = self.cleaned_data.get('type')

        if type_content == URL and url == '':
            raise forms.ValidationError('Este campo no puede esta vacio.')

        return url

    def clean_file(self):
        file = self.cleaned_data.get('file')
        type_content = self.cleaned_data.get('type')

        if type_content == LOCAL and file == '':
            raise forms.ValidationError('Este campo no puede esta vacio.')

        return file

    class Meta:
        model = ContentVideoText
        fields = "__all__"


class ContentTextVideoForm(forms.ModelForm):

    def clean_url(self):
        url = self.cleaned_data.get('url')
        type_content = self.cleaned_data.get('type')

        if type_content == URL and url == '':
            raise forms.ValidationError('Este campo no puede esta vacio.')

        return url

    def clean_file(self):
        file = self.cleaned_data.get('file')
        type_content = self.cleaned_data.get('type')

        if type_content == LOCAL and file == '':
            raise forms.ValidationError('Este campo no puede esta vacio.')

        return file

    class Meta:
        model = ContentTextVideo
        fields = "__all__"


class TypesForms(forms.ModelForm):

    def clean_name(self):
        name = self.cleaned_data.get('name')
        qfilter = Q(id__isnull=False)
        if self.instance is not None:
            qfilter.add(~Q(id=self.instance.id, ), qfilter.connector)

        type_value = self._meta.model.objects.filter(qfilter, name=name)
        if len(type_value) > 0:
            raise forms.ValidationError('El nombre ya existe.')
        return name

    def save(self, commit=True):
        instance = super(TypesForms, self).save(commit=False)
        instance.save()
        Types.objects.values('my_order').annotate(Count('id')).order_by().filter(id__count__gt=1)
        duplicate = Types.objects.values('my_order').annotate(Count('id')).order_by().filter(id__count__gt=1)
        if len(duplicate) > 0:
            Types.objects.filter(~Q(id=instance.id), my_order__gte=instance.my_order).update(my_order=F('my_order') + 1)

        instance.save()
        return instance

    class Meta:
        model = Types
        fields = "__all__"


class ServicesForms(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(ServicesForms, self).__init__(*args, **kwargs)
        if self.instance.id is not None:
            self.fields['code'].widget = ModelLinkWidget(f'{str(self.instance.id).zfill(4)}')
        else:
            self.fields['code'].widget = ModelLinkWidget('-')
            type_value = Types.objects.all()
            self.initial['my_order'] = type_value.last().my_order + 1 if len(type_value) > 0 else 1

    def save(self, commit=True):
        instance = super(ServicesForms, self).save(commit=False)
        instance.save()
        Services.objects.values('my_order').annotate(Count('id')).order_by().filter(id__count__gt=1)
        duplicate = Services.objects.values('my_order').annotate(Count('id')).order_by().filter(id__count__gt=1)
        if len(duplicate) > 0:
            Services.objects.filter(~Q(id=instance.id), my_order__gte=instance.my_order, is_active=True).update(
                my_order=F('my_order') + 1)
        Services.objects.filter(is_active=False).update(my_order=0)
        instance.save()

        template_list = get_template_fields(instance, None)

        text_content_first = ContentTextFirstServices
        gallery_content_first = ContentGalleryFirstServices
        text_image_first = ContentTextImageFirstServices
        text_content_second = ContentTextSecondServices
        gallery_content_second = ContentGallerySecondServices
        image_text_content = ContentImageTextServices
        text_image_second = ContentTextImageSecondServices
        text_content_third = ContentTextThirdServices
        gallery_content_third = ContentGalleryThirdServices
        text_content_fourth = ContentTextFourthServices
        gallery_content_fourth = ContentGalleryFourthServices
        text_content_fifth = ContentTextFifthServices
        gallery_content_fifth = ContentGalleryFifthServices
        text_content_sixth = ContentTextSixthServices
        text_content_seventh = ContentTextSeventhServices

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

        for key, value in template_list_to_delete.items():
            if key not in template_list:
                value.objects.filter(services_id=instance.id).delete()

        return instance

    code = forms.CharField(
        label=u'Código',
        required=False
    )

    class Meta:
        model = Services
        fields = "__all__"


class ContactsForms(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        self.request_user = kwargs.pop('request_user', None)
        super(ContactsForms, self).__init__(*args, **kwargs)
        request_user = self.request_user
        if self.instance.id is not None:
            self.fields['code'].widget = ModelLinkWidget(f'{str(self.instance.id).zfill(4)}')
        else:
            self.fields['code'].widget = ModelLinkWidget('-')

        self.initial['updated_date'] = datetime.now()
        self.initial['updated_user'] = f'{request_user.first_name} {request_user.last_name}'

    code = forms.CharField(
        label=u'Código',
        required=False
    )

    class Meta:
        model = Contacts
        fields = "__all__"
