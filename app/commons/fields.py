from django import forms

from ckeditor import fields
from ckeditor_uploader import widgets
from django import forms
from django.utils.safestring import mark_safe


class ModelLinkWidget(forms.Widget):
    def __init__(self, obj, attrs=None, attr_class='readonly'):
        self.object = obj
        self.attr_class = attr_class
        super(ModelLinkWidget, self).__init__(attrs)

    def render(self, name, value, attrs=None, renderer=None):
        if self.object:
            link = (u'<div required="false" class="{attr_class}">{text}</div>').format(text=self.object,
                                                                                       attr_class=self.attr_class)
            return mark_safe(link) if self.object else mark_safe(u'')


class ModelLinkNewWindowsWidget(forms.Widget):
    def __init__(self, obj, attrs=None, attr_class='readonly'):
        self.object = obj
        self.attr_class = attr_class
        super(ModelLinkNewWindowsWidget, self).__init__(attrs)

    def render(self, name, value, attrs=None, renderer=None):
        if self.object:
            a_tag = ''
            for obj in self.object:
                a_tag += f'<a href="{obj.image.url}">Ver Imagen </a>\n'
            link = (u'<div style="white-space: pre-line;" required="false" class="{attr_class}">{text}</div>').format(
                text=a_tag,
                attr_class=self.attr_class)
            return mark_safe(link) if self.object else mark_safe(u'')


class ModelLinkNewWindowsWidgetCustom(forms.Widget):
    def __init__(self, obj, attrs=None, attr_class='readonly'):
        self.object = obj
        self.attr_class = attr_class
        super(ModelLinkNewWindowsWidgetCustom, self).__init__(attrs)

    def render(self, name, value, attrs=None, renderer=None):
        return mark_safe(self.object) if self.object else mark_safe(u'')


class RichTextUploadingYoutubeField(fields.RichTextField):
    @staticmethod
    def _get_form_class():
        return RichTextUploadingYoutubeFormField


class RichTextUploadingYoutubeFormField(forms.fields.CharField):
    def __init__(self, config_name='default', extra_plugins=None, external_plugin_resources=None, *args, **kwargs):
        # extra_plugins = 'youtube',
        # external_plugin_resources = [(
        #     'youtube',
        #     '/static/youtube_2.1.14/youtube/',
        #     'plugin.js',
        # )]
        kwargs.update({'widget': widgets.CKEditorUploadingWidget(config_name=config_name, extra_plugins=extra_plugins,
                                                                 external_plugin_resources=external_plugin_resources)})
        super(RichTextUploadingYoutubeFormField, self).__init__(*args, **kwargs)
