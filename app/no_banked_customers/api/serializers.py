from rest_framework import serializers
from app.no_banked_customers.models import (ThemesNoBanked, SubThemeNoBanked, TipsNoBanked, ContentTextSeventhNoBanked,
                                            ContentTextSixthNoBanked, ContentTextFifthNoBanked,
                                            ContentTextFourthNoBanked,
                                            ContentTextThirdNoBanked, ContentTextFirstNoBanked,
                                            ContentTextSecondNoBanked, ContentGalleryThirdNoBanked,
                                            ContentGalleryFourthNoBanked,
                                            ContentGallerySecondNoBanked, ContentGalleryFirstNoBanked,
                                            ContentTextImageFirstNoBanked,
                                            ContentImageNoBanked, ContentVideoNoBanked, ContentTextImageSecondNoBanked,
                                            ContentGalleryFifthNoBanked, ContentImageTextNoBanked)
from app.commons.supports import get_template_fields as Spr_get_template_fields
from django.conf import settings
from app.commons.constants import ACTIVE
from abc import ABC


class FilterSerializer(serializers.ListSerializer, ABC):

    def to_representation(self, data):
        data = data.filter(is_active=ACTIVE).order_by('id')
        return super().to_representation(data)


class SubThemeNoBankedSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubThemeNoBanked
        fields = "__all__"
        list_serializer_class = FilterSerializer


class ThemeNoBankedSerializer(serializers.ModelSerializer):
    sub_theme = SubThemeNoBankedSerializer(source='subthemenobanked_set', many=True)

    class Meta:
        model = ThemesNoBanked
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
        model = ContentImageTextNoBanked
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
        model = ContentTextImageFirstNoBanked
        fields = '__all__'


class ContentTextImageSecondSerializer(serializers.ModelSerializer):
    image_desktop = serializers.SerializerMethodField()

    # image_mobile = serializers.SerializerMethodField()

    @classmethod
    def get_image_desktop(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image_desktop.url}' if obj.image_desktop else ''

    # @classmethod
    # def get_image_mobile(cls, obj):
    #     return f'{settings.BASE_URL_FRONTEND}{obj.image_mobile.url}' if obj.image_mobile else ''

    class Meta:
        model = ContentTextImageSecondNoBanked
        fields = '__all__'


class ContentVideoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentVideoNoBanked
        fields = '__all__'


class ContentImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentImageNoBanked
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
        model = ContentGalleryFirstNoBanked
        fields = '__all__'


class ContentGallerySecondSerializer(serializers.ModelSerializer):
    image_desktop = serializers.SerializerMethodField()

    # image_mobile = serializers.SerializerMethodField()

    @classmethod
    def get_image_desktop(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image_desktop.url}' if obj.image_desktop else ''

    # @classmethod
    # def get_image_mobile(cls, obj):
    #    return f'{settings.BASE_URL_FRONTEND}{obj.image_mobile.url}' if obj.image_mobile else ''

    class Meta:
        model = ContentGallerySecondNoBanked
        fields = '__all__'


class ContentGalleryThirdSerializer(serializers.ModelSerializer):
    image_desktop = serializers.SerializerMethodField()

    # image_mobile = serializers.SerializerMethodField()

    @classmethod
    def get_image_desktop(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image_desktop.url}' if obj.image_desktop else ''

    # @classmethod
    # def get_image_mobile(cls, obj):
    #    return f'{settings.BASE_URL_FRONTEND}{obj.image_mobile.url}' if obj.image_mobile else ''

    class Meta:
        model = ContentGalleryThirdNoBanked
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
        model = ContentGalleryFourthNoBanked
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
        model = ContentGalleryFifthNoBanked
        fields = '__all__'


class ContentTextFirstSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextFirstNoBanked
        fields = '__all__'


class ContentTextSecondSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextSecondNoBanked
        fields = '__all__'


class ContentTextThirdSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextThirdNoBanked
        fields = '__all__'


class ContentTextFourthSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextFourthNoBanked
        fields = '__all__'


class ContentTextFifthSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextFifthNoBanked
        fields = '__all__'


class ContentTextSixthSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextSixthNoBanked
        fields = '__all__'


class ContentTextSeventhSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextSeventhNoBanked
        fields = '__all__'


class TipsNoBankedSerializers(serializers.ModelSerializer):
    template_fields = serializers.SerializerMethodField()

    text_content_first = ContentTextFirstSerializer(source='contenttextfirstnobanked_set', many=True)
    gallery_content_first = ContentGalleryFirstSerializer(source='contentgalleryfirstnobanked_set', many=True)
    text_image_first = ContentTextImageFirstSerializer(source='contenttextimagefirstnobanked_set', many=True)
    text_content_second = ContentTextSecondSerializer(source='contenttextsecondnobanked_set', many=True)
    gallery_content_second = ContentGallerySecondSerializer(source='contentgallerysecondnobanked_set', many=True)
    image_text_content = ContentImageTextSerializer(source='contentimagetextnobanked_set', many=True)
    text_image_second = ContentTextImageSecondSerializer(source='contenttextimagesecondnobanked_set', many=True)
    text_content_third = ContentTextThirdSerializer(source='contenttextthirdnobanked_set', many=True)
    gallery_content_third = ContentGalleryThirdSerializer(source='contentgallerythirdnobanked_set', many=True)
    text_content_fourth = ContentTextFourthSerializer(source='contenttextfourthnobanked_set', many=True)
    gallery_content_fourth = ContentGalleryFourthSerializer(source='contentgalleryfourthnobanked_set', many=True)
    text_content_fifth = ContentTextFifthSerializer(source='contenttextfifthnobanked_set', many=True)
    gallery_content_fifth = ContentGalleryFifthSerializer(source='contentgalleryfifthnobanked_set', many=True)
    text_content_sixth = ContentTextSixthSerializer(source='contenttextsixthnobanked_set', many=True)
    text_content_seventh = ContentTextSeventhSerializer(source='contenttextseventhnobanked_set', many=True)
    file = serializers.SerializerMethodField()

    @classmethod
    def get_template_fields(cls, obj):
        """
                Field to return structure to use in template
        """
        template_list = None
        return Spr_get_template_fields(obj, template_list)

    @classmethod
    def get_file(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.file.url}' if obj.file else ''

    class Meta:
        model = TipsNoBanked
        fields = "__all__"
