from django import forms
from .models import (ThemesBanked, SubThemeBanked, ContentVideoTextBanked, ContentTextVideoBanked,
                     ContentTextFirstBanked, ContentTextSecondBanked,
                     ContentGalleryFirstBanked, ContentGallerySecondBanked, ContentTextThirdBanked,
                     ContentTextFourthBanked, ContentImageBanked, ContentVideoBanked, ContentTextImageFirstBanked,
                     ContentTextImageSecondBanked, ContentImageTextBanked, ContentGalleryThirdBanked,
                     ContentGalleryFourthBanked, ContentTextFifthBanked, ContentGalleryFifthBanked,
                     ContentTextSixthBanked, ContentTextSeventhBanked)
from app.commons.fields import ModelLinkWidget
from django.db.models import Count, Q, F
from app.commons.constants import ACTIVE, DESACTIVATED, VIDEO, IMAGE, URL, LOCAL
from upload_validator import FileTypeValidator
from app.commons.supports import get_template_fields
from app.commons.validators import ImageDimensionsValidator


class ContentTextVideoBankedForm(forms.ModelForm):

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
        model = ContentTextVideoBanked
        fields = "__all__"


class ContentVideoTextBankedForm(forms.ModelForm):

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
        model = ContentVideoTextBanked
        fields = "__all__"


class TipsBankedForms(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(TipsBankedForms, self).__init__(*args, **kwargs)
        if self.instance.id is not None:
            self.fields['code'].widget = ModelLinkWidget(f'{str(self.instance.id).zfill(4)}')
            forms.Select([(th.id, th.title) for th in
                          SubThemeBanked.objects.filter(is_active=ACTIVE,
                                                        theme_id=self.instance.theme.id)])
            self.initial['sub_theme'] = self.instance.sub_theme.id if self.instance.sub_theme else ''
        else:
            self.fields['code'].widget = ModelLinkWidget('-')

    # def clean_relevant(self):
    #     relevant = self.cleaned_data.get('relevant')
    #     theme = self.cleaned_data.get('theme')
    #     if relevant in ('1', '2'):
    #         qfilter = Q(id__isnull=False)
    #         if self.instance is not None:
    #             qfilter.add(~Q(id=self.instance.id, ), qfilter.connector)
    #
    #         if self._meta.model.objects.filter(qfilter, relevant=relevant, theme=theme).exists():
    #             raise forms.ValidationError(u'No puede duplicar el campo "Relevante" para este Tema')
    #
    #     return relevant
    def clean(self):
        relevant = self.cleaned_data.get('relevant')
        theme = self.cleaned_data.get('theme')
        sub_theme = self.cleaned_data.get('sub_theme')
        if relevant in ('1', '2'):
            qfilter = Q(id__isnull=False)
            if self.instance is not None:
                qfilter.add(~Q(id=self.instance.id, ), qfilter.connector)

            if sub_theme:
                qfilter.add(Q(sub_theme=sub_theme, ), qfilter.connector)
            else:
                qfilter.add(Q(sub_theme__isnull=True, ), qfilter.connector)

            if theme:
                qfilter.add(Q(theme=theme, ), qfilter.connector)

            if self._meta.model.objects.filter(qfilter, relevant=relevant).exists():
                raise forms.ValidationError(
                    f'No puede duplicar el campo "Relevante" para este {"Tema" if not sub_theme else "Sub Tema"}')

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

    def save(self, commit=True):
        instance = super(TipsBankedForms, self).save(commit=False)
        template_list = get_template_fields(instance, None)

        text_content_first = ContentTextFirstBanked
        gallery_content_first = ContentGalleryFirstBanked
        text_image_first = ContentTextImageFirstBanked
        text_content_second = ContentTextSecondBanked
        gallery_content_second = ContentGallerySecondBanked
        image_text_content = ContentImageTextBanked
        text_image_second = ContentTextImageSecondBanked
        text_content_third = ContentTextThirdBanked
        gallery_content_third = ContentGalleryThirdBanked
        text_content_fourth = ContentTextFourthBanked
        gallery_content_fourth = ContentGalleryFourthBanked
        text_content_fifth = ContentTextFifthBanked
        gallery_content_fifth = ContentGalleryFifthBanked
        text_content_sixth = ContentTextSixthBanked
        text_content_seventh = ContentTextSeventhBanked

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
                value.objects.filter(tips_id=instance.id).delete()

        return instance

    code = forms.CharField(
        label=u'Código',
        required=False
    )

    theme = forms.ModelChoiceField(
        queryset=ThemesBanked.objects.filter(is_active=ACTIVE),
        label=u'Tema',
        required=True,
    )

    sub_theme = forms.ModelChoiceField(
        queryset=SubThemeBanked.objects.filter(is_active=ACTIVE),
        label=u'Sub Tema',
        required=False,
    )


class SubThemeForms(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(SubThemeForms, self).__init__(*args, **kwargs)
        if self.instance.id is not None:
            self.fields['position'].widget = ModelLinkWidget(f'{self.instance.my_order}')
        else:
            self.fields['position'].widget = ModelLinkWidget('-')

    position = forms.CharField(
        label=u'',
        required=False
    )

    class Meta:
        model = SubThemeBanked
        fields = "__all__"


class ThemeForms(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(ThemeForms, self).__init__(*args, **kwargs)
        if self.instance.id is not None:
            self.fields['code'].widget = ModelLinkWidget(f'{str(self.instance.id).zfill(4)}')
        else:
            self.fields['code'].widget = ModelLinkWidget('-')

    def clean_title(self):
        title = self.cleaned_data.get('title')
        qfilter = Q(id__isnull=False)
        if self.instance is not None:
            qfilter.add(~Q(id=self.instance.id, ), qfilter.connector)
        theme = ThemesBanked.objects.filter(qfilter, title=title)
        if theme.exists():
            raise forms.ValidationError(u'Error: El tema ingresado ya existe')
        return title

    def save(self, commit=True):
        instance = super(ThemeForms, self).save(commit=False)
        instance.save()
        ThemesBanked.objects.values('my_order').annotate(Count('id')).order_by().filter(id__count__gt=1)
        duplicate = ThemesBanked.objects.values('my_order').annotate(Count('id')).order_by().filter(id__count__gt=1)
        if len(duplicate) > 0:
            ThemesBanked.objects.filter(~Q(id=instance.id), my_order__gte=instance.my_order, is_active=ACTIVE).update(
                my_order=F('my_order') + 1)
        ThemesBanked.objects.filter(is_active=DESACTIVATED).update(my_order=0)
        instance.save()
        return instance

    code = forms.CharField(
        label=u'Código',
        required=False
    )

    class Meta:
        model = ThemesBanked
        fields = "__all__"
