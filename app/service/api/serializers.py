from rest_framework import serializers
from app.service.models import (Types, Services, Contacts,
                                ContentImageServices, ContentVideoServices,
                                ContentImageTextServices,
                                ContentTextFirstServices, ContentTextSecondServices,
                                ContentTextThirdServices,
                                ContentTextFourthServices, ContentTextFifthServices,
                                ContentTextSixthServices,
                                ContentTextSeventhServices, ContentGalleryFirstServices,
                                ContentGallerySecondServices, ContentGalleryThirdServices,
                                ContentGalleryFourthServices, ContentGalleryFifthServices,
                                ContentTextImageFirstServices, ContentTextImageSecondServices,
                                ButtonItemService
                                )
from app.commons.supports import get_template_fields as Spr_get_template_fields
from django.conf import settings


class TypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Types
        fields = '__all__'


class ContentImageTextSerializer(serializers.ModelSerializer):
    image_desktop = serializers.SerializerMethodField()

    # image_mobile = serializers.SerializerMethodField()

    @classmethod
    def get_image_desktop(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image_desktop.url}' if obj.image_desktop else ''

    # @classmethod
    # def get_image_mobile(cls, obj):
    #    return f'{settings.BASE_URL_FRONTEND}{obj.image_mobile.url}' if obj.image_mobile else ''

    class Meta:
        model = ContentImageTextServices
        fields = '__all__'


class ContentTextImageFirstSerializer(serializers.ModelSerializer):
    image_desktop = serializers.SerializerMethodField()

    # image_mobile = serializers.SerializerMethodField()

    @classmethod
    def get_image_desktop(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image_desktop.url}' if obj.image_desktop else ''

    # @classmethod
    # def get_image_mobile(cls, obj):
    #     return f'{settings.BASE_URL_FRONTEND}{obj.image_mobile.url}' if obj.image_mobile else ''

    class Meta:
        model = ContentTextImageFirstServices
        fields = '__all__'


class ContentTextImageSecondSerializer(serializers.ModelSerializer):
    image_desktop = serializers.SerializerMethodField()

    # image_mobile = serializers.SerializerMethodField()

    @classmethod
    def get_image_desktop(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image_desktop.url}' if obj.image_desktop else ''

    # @classmethod
    # def get_image_mobile(cls, obj):
    #    return f'{settings.BASE_URL_FRONTEND}{obj.image_mobile.url}' if obj.image_mobile else ''

    class Meta:
        model = ContentTextImageSecondServices
        fields = '__all__'


class ContentVideoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentVideoServices
        fields = '__all__'


class ContentImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentImageServices
        fields = '__all__'


class ContentGalleryFirstSerializer(serializers.ModelSerializer):
    image_desktop = serializers.SerializerMethodField()

    # image_mobile = serializers.SerializerMethodField()

    @classmethod
    def get_image_desktop(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image_desktop.url}' if obj.image_desktop else ''

    # @classmethod
    # def get_image_mobile(cls, obj):
    #     return f'{settings.BASE_URL_FRONTEND}{obj.image_mobile.url}' if obj.image_mobile else ''

    class Meta:
        model = ContentGalleryFirstServices
        fields = '__all__'


class ContentGallerySecondSerializer(serializers.ModelSerializer):
    image_desktop = serializers.SerializerMethodField()

    # image_mobile = serializers.SerializerMethodField()

    @classmethod
    def get_image_desktop(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image_desktop.url}' if obj.image_desktop else ''

    # @classmethod
    # def get_image_mobile(cls, obj):
    #     return f'{settings.BASE_URL_FRONTEND}{obj.image_mobile.url}' if obj.image_mobile else ''

    class Meta:
        model = ContentGallerySecondServices
        fields = '__all__'


class ContentGalleryThirdSerializer(serializers.ModelSerializer):
    image_desktop = serializers.SerializerMethodField()

    # image_mobile = serializers.SerializerMethodField()

    @classmethod
    def get_image_desktop(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image_desktop.url}' if obj.image_desktop else ''

    # @classmethod
    # def get_image_mobile(cls, obj):
    #     return f'{settings.BASE_URL_FRONTEND}{obj.image_mobile.url}' if obj.image_mobile else ''
    class Meta:
        model = ContentGalleryThirdServices
        fields = '__all__'


class ContentGalleryFourthSerializer(serializers.ModelSerializer):
    image_desktop = serializers.SerializerMethodField()

    # image_mobile = serializers.SerializerMethodField()

    @classmethod
    def get_image_desktop(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image_desktop.url}' if obj.image_desktop else ''

    # @classmethod
    # def get_image_mobile(cls, obj):
    #     return f'{settings.BASE_URL_FRONTEND}{obj.image_mobile.url}' if obj.image_mobile else ''

    class Meta:
        model = ContentGalleryFourthServices
        fields = '__all__'


class ContentGalleryFifthSerializer(serializers.ModelSerializer):
    image_desktop = serializers.SerializerMethodField()

    # image_mobile = serializers.SerializerMethodField()

    @classmethod
    def get_image_desktop(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image_desktop.url}' if obj.image_desktop else ''

    # @classmethod
    # def get_image_mobile(cls, obj):
    #     return f'{settings.BASE_URL_FRONTEND}{obj.image_mobile.url}' if obj.image_mobile else ''

    class Meta:
        model = ContentGalleryFifthServices
        fields = '__all__'


class ContentTextFirstSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextFirstServices
        fields = '__all__'


class ContentTextSecondSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextSecondServices
        fields = '__all__'


class ContentTextThirdSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextThirdServices
        fields = '__all__'


class ContentTextFourthSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextFourthServices
        fields = '__all__'


class ContentTextFifthSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextFifthServices
        fields = '__all__'


class ContentTextSixthSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextSixthServices
        fields = '__all__'


class ContentTextSeventhSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextSeventhServices
        fields = '__all__'

class ButtonItemServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = ButtonItemService
        fields = '__all__'


class ServicesSerializer(serializers.ModelSerializer):
    template_fields = serializers.SerializerMethodField()

    text_content_first = ContentTextFirstSerializer(source='contenttextfirstservices_set', many=True)
    gallery_content_first = ContentGalleryFirstSerializer(source='contentgalleryfirstservices_set', many=True)
    text_image_first = ContentTextImageFirstSerializer(source='contenttextimagefirstservices_set', many=True)
    text_content_second = ContentTextSecondSerializer(source='contenttextsecondservices_set', many=True)
    gallery_content_second = ContentGallerySecondSerializer(source='contentgallerysecondservices_set', many=True)
    image_text_content = ContentImageTextSerializer(source='contentimagetextservices_set', many=True)
    text_image_second = ContentTextImageSecondSerializer(source='contenttextimagesecondservices_set', many=True)
    text_content_third = ContentTextThirdSerializer(source='contenttextthirdservices_set', many=True)
    gallery_content_third = ContentGalleryThirdSerializer(source='contentgallerythirdservices_set', many=True)
    text_content_fourth = ContentTextFourthSerializer(source='contenttextfourthservices_set', many=True)
    gallery_content_fourth = ContentGalleryFourthSerializer(source='contentgalleryfourthservices_set', many=True)
    text_content_fifth = ContentTextFifthSerializer(source='contenttextfifthservices_set', many=True)
    gallery_content_fifth = ContentGalleryFifthSerializer(source='contentgalleryfifthservices_set', many=True)
    text_content_sixth = ContentTextSixthSerializer(source='contenttextsixthservices_set', many=True)
    text_content_seventh = ContentTextSeventhSerializer(source='contenttextseventhservices_set', many=True)
    button = ButtonItemServiceSerializer(source='buttonitemservice_set', many=True)

    @classmethod
    def get_template_fields(cls, obj):
        """
                Field to return structure to use in template
        """
        template_list = None
        return Spr_get_template_fields(obj, template_list)

    image = serializers.SerializerMethodField()
    file = serializers.SerializerMethodField()
    seo_image = serializers.SerializerMethodField()

    @classmethod
    def get_seo_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.seo_image.url}' if obj.seo_image else ''

    @classmethod
    def get_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image.url}' if obj.image else ''

    @classmethod
    def get_file(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.file.url}' if obj.file else ''

    class Meta:
        model = Services
        fields = '__all__'


class ContactsSerializer(serializers.ModelSerializer):

    def create(self, validated_data):
        # SENDMAIL CONFIRMATION
        # SENDMAIL ASBANC
        return Contacts.objects.create(**validated_data)

    class Meta:
        model = Contacts
        fields = '__all__'
        read_only_fields = ('updated_date', 'register_date')
