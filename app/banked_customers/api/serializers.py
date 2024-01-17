from rest_framework import serializers
from app.banked_customers.models import (ThemesBanked, SubThemeBanked, TipsBanked, ContentTextFirstBanked,
                                         ContentTextSecondBanked, ContentTextThirdBanked, ContentGalleryThirdBanked,
                                         ContentTextFourthBanked, ContentGalleryFirstBanked, ContentGallerySecondBanked,
                                         ContentImageBanked, ContentVideoBanked, ContentTextImageFirstBanked,
                                         ContentTextImageSecondBanked, ContentTextVideoBanked, ContentImageTextBanked,
                                         ContentVideoTextBanked, ContentTextSixthBanked, ContentTextFifthBanked,
                                         ContentTextSeventhBanked, ContentGalleryFifthBanked,
                                         ContentGalleryFourthBanked)
from app.commons.supports import get_template_fields as Spr_get_template_fields
from django.conf import settings
from app.commons.constants import ACTIVE
from abc import ABC


class FilterSerializer(serializers.ListSerializer, ABC):

    def to_representation(self, data):
        data = data.filter(is_active=ACTIVE).order_by('id')
        return super().to_representation(data)


class SubThemeBankedSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubThemeBanked
        fields = "__all__"
        list_serializer_class = FilterSerializer


class ThemeBankedSerializer(serializers.ModelSerializer):
    sub_theme = SubThemeBankedSerializer(source='subthemebanked_set', many=True)

    class Meta:
        model = ThemesBanked
        fields = '__all__'
        FilterSerializer


class ContentVideoTextSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentVideoTextBanked
        fields = '__all__'


class ContentImageTextSerializer(serializers.ModelSerializer):
    image_desktop = serializers.SerializerMethodField()

    # image_mobile = serializers.SerializerMethodField()

    @classmethod
    def get_image_desktop(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image_desktop.url}' if obj.image_desktop else ''

    # @classmethod
    # def get_image_mobile(cls, obj):
    #     return f'{settings.BASE_URL_FRONTEND}{obj.image_mobile.url}' if obj.image_mobile else ''

    class Meta:
        model = ContentImageTextBanked
        fields = '__all__'


class ContentTextVideoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextVideoBanked
        fields = '__all__'


class ContentTextImageFirstSerializer(serializers.ModelSerializer):
    image_desktop = serializers.SerializerMethodField()

    # image_mobile = serializers.SerializerMethodField()

    @classmethod
    def get_image_desktop(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image_desktop.url}' if obj.image_desktop else ''

    # @classmethod
    # def get_image_mobile(cls, obj):
    #    return f'{settings.BASE_URL_FRONTEND}{obj.image_mobile.url}' if obj.image_mobile else ''

    class Meta:
        model = ContentTextImageFirstBanked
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
        model = ContentTextImageSecondBanked
        fields = '__all__'


class ContentVideoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentVideoBanked
        fields = '__all__'


class ContentImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentImageBanked
        fields = '__all__'


class ContentGalleryFirstSerializer(serializers.ModelSerializer):
    image_desktop = serializers.SerializerMethodField()

    # image_mobile = serializers.SerializerMethodField()

    @classmethod
    def get_image_desktop(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image_desktop.url}' if obj.image_desktop else ''

    # @classmethod
    # def get_image_mobile(cls, obj):
    #    return f'{settings.BASE_URL_FRONTEND}{obj.image_mobile.url}' if obj.image_mobile else ''

    class Meta:
        model = ContentGalleryFirstBanked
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
        model = ContentGallerySecondBanked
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
        model = ContentGalleryThirdBanked
        fields = '__all__'


class ContentGalleryFourthSerializer(serializers.ModelSerializer):
    image_desktop = serializers.SerializerMethodField()

    # image_mobile = serializers.SerializerMethodField()

    @classmethod
    def get_image_desktop(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image_desktop.url}' if obj.image_desktop else ''

    # @classmethod
    # def get_image_mobile(cls, obj):
    #    return f'{settings.BASE_URL_FRONTEND}{obj.image_mobile.url}' if obj.image_mobile else ''

    class Meta:
        model = ContentGalleryFourthBanked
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
        model = ContentGalleryFifthBanked
        fields = '__all__'


class ContentTextFirstSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextFirstBanked
        fields = '__all__'


class ContentTextSecondSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextSecondBanked
        fields = '__all__'


class ContentTextThirdSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextThirdBanked
        fields = '__all__'


class ContentTextFourthSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextFourthBanked
        fields = '__all__'


class ContentTextFifthSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextFifthBanked
        fields = '__all__'


class ContentTextSixthSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextSixthBanked
        fields = '__all__'


class ContentTextSeventhSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextSeventhBanked
        fields = '__all__'


class TipsBankedSerializers(serializers.ModelSerializer):
    template_fields = serializers.SerializerMethodField()

    text_content_first = ContentTextFirstSerializer(source='contenttextfirstbanked_set', many=True)
    gallery_content_first = ContentGalleryFirstSerializer(source='contentgalleryfirstbanked_set', many=True)
    text_image_first = ContentTextImageFirstSerializer(source='contenttextimagefirstbanked_set', many=True)
    text_content_second = ContentTextSecondSerializer(source='contenttextsecondbanked_set', many=True)
    gallery_content_second = ContentGallerySecondSerializer(source='contentgallerysecondbanked_set', many=True)
    image_text_content = ContentImageTextSerializer(source='contentimagetextbanked_set', many=True)
    text_image_second = ContentTextImageSecondSerializer(source='contenttextimagesecondbanked_set', many=True)
    text_content_third = ContentTextThirdSerializer(source='contenttextthirdbanked_set', many=True)
    gallery_content_third = ContentGalleryThirdSerializer(source='contentgallerythirdbanked_set', many=True)
    text_content_fourth = ContentTextFourthSerializer(source='contenttextfourthbanked_set', many=True)
    gallery_content_fourth = ContentGalleryFourthSerializer(source='contentgalleryfourthbanked_set', many=True)
    text_content_fifth = ContentTextFifthSerializer(source='contenttextfifthbanked_set', many=True)
    gallery_content_fifth = ContentGalleryFifthSerializer(source='contentgalleryfifthbanked_set', many=True)
    text_content_sixth = ContentTextSixthSerializer(source='contenttextsixthbanked_set', many=True)
    text_content_seventh = ContentTextSeventhSerializer(source='contenttextseventhbanked_set', many=True)

    file = serializers.SerializerMethodField()

    @classmethod
    def get_file(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.file.url}' if obj.file else ''

    @classmethod
    def get_template_fields(cls, obj):
        """
                Field to return structure to use in template
        """
        template_list = None
        return Spr_get_template_fields(obj, template_list)

    class Meta:
        model = TipsBanked
        fields = "__all__"
