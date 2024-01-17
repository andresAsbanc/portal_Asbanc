import cloudmersive_virus_api_client
from cloudmersive_virus_api_client.rest import ApiException
from django.conf import settings
from django import forms
from app.commons.constants import (TEMPLATE_1,
                                   TEMPLATE_2,
                                   TEMPLATE_3,
                                   TEMPLATE_4,
                                   TEMPLATE_5,
                                   TEMPLATE_6,
                                   TEMPLATE_7,
                                   TEMPLATE_8)


def get_fields_textarea(model):
    return [md_field.name for md_field in model._meta.get_fields() if md_field.__class__.__name__ == 'TextField']


def get_virus_scan(input_file):
    if settings.VIRUS_ACTIVE:
        api_instance = cloudmersive_virus_api_client.ScanApi()
        # input_file = 'C:\\Temp\\input.csv'  # file | Input file to perform the operation on.
        api_instance.api_client.configuration.api_key = {}
        api_instance.api_client.configuration.api_key['Apikey'] = settings.VIRUS_KEY

        try:
            # Scan a file for viruses
            api_response = api_instance.scan_file(input_file)
            print(api_response)
        except ApiException as e:
            raise forms.ValidationError("Excepción al llamar a ScanApi -> scan_file: %s\n" % e)


def get_template_fields(obj, template_list):
    if obj.template == TEMPLATE_1:
        template_list = ['text_content_first', 'text_image_first']
    elif obj.template == TEMPLATE_2:
        template_list = ['text_content_first', 'gallery_content_first', 'text_content_second']
    elif obj.template == TEMPLATE_3:
        template_list = ['text_content_first', 'gallery_content_first', 'text_content_second']
    elif obj.template == TEMPLATE_4:
        template_list = ['text_content_first', 'gallery_content_first', 'text_content_second',
                         'gallery_content_second', 'text_content_third', 'text_content_fourth']
    elif obj.template == TEMPLATE_5:
        template_list = ['text_content_first', 'gallery_content_first', 'text_image_first', 'text_content_second',
                         'image_text_content', 'text_image_second', 'text_content_third', 'gallery_content_third',
                         'text_content_fourth']
    elif obj.template == TEMPLATE_6:
        template_list = ['gallery_content_first', 'text_content_second', 'gallery_content_second',
                         'text_content_third',
                         'gallery_content_third', 'text_content_fourth', 'gallery_content_fourth',
                         'text_content_fifth',
                         'gallery_content_fifth', 'text_content_sixth', 'text_content_seventh']
    elif obj.template == TEMPLATE_7:
        template_list = ['text_content_first', 'media_content_first', 'gallery_content_first', 'text_content_second',
                         'gallery_content_second', 'text_content_fourth']

    elif obj.template == TEMPLATE_8:
        template_list = ['text_content_first', 'media_content_first', 'text_content_second',
                         'gallery_content_second', 'text_content_third', 'gallery_content_first']

    return template_list
