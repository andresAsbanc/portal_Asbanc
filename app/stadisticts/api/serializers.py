from abc import ABC

from rest_framework import serializers
from app.stadisticts.models import (Rates, TrimesterReports, ListReports, BankingReports, ListBankingReports,
                                    ContentImageBankingReports, ContentVideoBankingReports,
                                    ContentImageTextBankingReports,
                                    ContentTextFirstBankingReports, ContentTextSecondBankingReports,
                                    ContentTextThirdBankingReports,
                                    ContentTextFourthBankingReports, ContentTextFifthBankingReports,
                                    ContentTextSixthBankingReports,
                                    ContentTextSeventhBankingReports, ContentGalleryFirstBankingReports,
                                    ContentGallerySecondBankingReports, ContentGalleryThirdBankingReports,
                                    ContentGalleryFourthBankingReports, ContentGalleryFifthBankingReports,
                                    ContentTextImageFirstBankingReports, ContentTextImageSecondBankingReports,
                                    ContentTitleTextFourthBankingReports
                                    )
from app.commons.supports import get_template_fields as Spr_get_template_fields
from app.commons.constants import ACTIVE
from django.conf import settings


class ListBankingReportsBaseSerializers(serializers.ModelSerializer):
    class Meta:
        model = ListBankingReports
        fields = "__all__"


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
        model = ContentImageTextBankingReports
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
        model = ContentTextImageFirstBankingReports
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
        model = ContentTextImageSecondBankingReports
        fields = '__all__'


class ContentVideoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentVideoBankingReports
        fields = '__all__'


class ContentImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentImageBankingReports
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
        model = ContentGalleryFirstBankingReports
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
        model = ContentGallerySecondBankingReports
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
        model = ContentGalleryThirdBankingReports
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
        model = ContentGalleryFourthBankingReports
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
        model = ContentGalleryFifthBankingReports
        fields = '__all__'


class ContentTextFirstSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextFirstBankingReports
        fields = '__all__'


class ContentTextSecondSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextSecondBankingReports
        fields = '__all__'


class ContentTextThirdSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextThirdBankingReports
        fields = '__all__'


class ContentTitleTextFourthSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTitleTextFourthBankingReports
        fields = '__all__'


class ContentTextFourthSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextFourthBankingReports
        fields = '__all__'


class ContentTextFifthSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextFifthBankingReports
        fields = '__all__'


class ContentTextSixthSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextSixthBankingReports
        fields = '__all__'


class ContentTextSeventhSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextSeventhBankingReports
        fields = '__all__'


class ListBankingReportsSerializers(ListBankingReportsBaseSerializers):
    template_fields = serializers.SerializerMethodField()

    text_content_first = ContentTextFirstSerializer(source='contenttextfirstbankingreports_set', many=True)
    gallery_content_first = ContentGalleryFirstSerializer(source='contentgalleryfirstbankingreports_set', many=True)
    text_image_first = ContentTextImageFirstSerializer(source='contenttextimagefirstbankingreports_set', many=True)
    text_content_second = ContentTextSecondSerializer(source='contenttextsecondbankingreports_set', many=True)
    gallery_content_second = ContentGallerySecondSerializer(source='contentgallerysecondbankingreports_set', many=True)
    image_text_content = ContentImageTextSerializer(source='contentimagetextbankingreports_set', many=True)
    text_image_second = ContentTextImageSecondSerializer(source='contenttextimagesecondbankingreports_set', many=True)
    text_content_third = ContentTextThirdSerializer(source='contenttextthirdbankingreports_set', many=True)
    gallery_content_third = ContentGalleryThirdSerializer(source='contentgallerythirdbankingreports_set', many=True)
    title_text_content_fourth = ContentTitleTextFourthSerializer(source='contenttitletextfourthbankingreports_set',
                                                                 many=True)
    text_content_fourth = ContentTextFourthSerializer(source='contenttextfourthbankingreports_set', many=True)
    gallery_content_fourth = ContentGalleryFourthSerializer(source='contentgalleryfourthbankingreports_set', many=True)
    text_content_fifth = ContentTextFifthSerializer(source='contenttextfifthbankingreports_set', many=True)
    gallery_content_fifth = ContentGalleryFifthSerializer(source='contentgalleryfifthbankingreports_set', many=True)
    text_content_sixth = ContentTextSixthSerializer(source='contenttextsixthbankingreports_set', many=True)
    text_content_seventh = ContentTextSeventhSerializer(source='contenttextseventhbankingreports_set', many=True)
    seo_image = serializers.SerializerMethodField()

    @classmethod
    def get_seo_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.seo_image.url}' if obj.seo_image else ''

    @classmethod
    def get_template_fields(cls, obj):
        """
                Field to return structure to use in template
        """
        template_list = None
        return Spr_get_template_fields(obj, template_list)


class ListBankingReportsReducedHomeSerializers(serializers.ModelSerializer):
    text_content_first = ContentTextFirstSerializer(source='contenttextfirstbankingreports_set', many=True)
    file = serializers.SerializerMethodField()

    @classmethod
    def get_file(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.file.url}' if obj.file else ''

    class Meta:
        model = ListBankingReports
        fields = "__all__"


class IsActiveListSerializer(serializers.ListSerializer, ABC):

    def to_representation(self, data):
        data = data.filter(is_active=ACTIVE).order_by('-register_date')
        return super().to_representation(data)


class ListBankingReportsReducedSerializers(ListBankingReportsBaseSerializers):
    text_content_first = ContentTextFirstSerializer(source='contenttextfirstbankingreports_set', many=True)
    file = serializers.SerializerMethodField()

    @classmethod
    def get_file(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.file.url}' if obj.file else ''

    class Meta:
        model = ListBankingReports
        fields = "__all__"
        list_serializer_class = IsActiveListSerializer


class BankingReportsSerializers(serializers.ModelSerializer):
    list_banking_reports = ListBankingReportsReducedSerializers(source='listbankingreports_set', many=True)

    class Meta:
        model = BankingReports
        fields = "__all__"


class RatesSerializers(serializers.ModelSerializer):
    file_limabor = serializers.SerializerMethodField()
    file_limabor_second = serializers.SerializerMethodField()
    file_limabor_third = serializers.SerializerMethodField()
    file_limabor_fourth = serializers.SerializerMethodField()
    file_limabor_fifth = serializers.SerializerMethodField()
    file_evolution = serializers.SerializerMethodField()

    @classmethod
    def get_file_limabor(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.file_limabor.url}' if obj.file_limabor else ''

    @classmethod
    def get_file_limabor_second(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.file_limabor_second.url}' if obj.file_limabor_second else ''

    @classmethod
    def get_file_limabor_third(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.file_limabor_third.url}' if obj.file_limabor_third else ''

    @classmethod
    def get_file_limabor_fourth(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.file_limabor_fourth.url}' if obj.file_limabor_fourth else ''

    @classmethod
    def get_file_limabor_fifth(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.file_limabor_fifth.url}' if obj.file_limabor_fifth else ''

    @classmethod
    def get_file_evolution(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.file_evolution.url}' if obj.file_evolution else ''

    class Meta:
        model = Rates
        fields = "__all__"


class OrderingBySerializer(serializers.ListSerializer, ABC):

    def to_representation(self, data):
        data = data.all().order_by('-year', 'trimester')
        return super().to_representation(data)


class ListReportsSerializers(serializers.ModelSerializer):
    file_evolution = serializers.SerializerMethodField()

    @classmethod
    def get_file_evolution(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.file_evolution.url}' if obj.file_evolution else ''

    class Meta:
        model = ListReports
        fields = "__all__"
        list_serializer_class = OrderingBySerializer


class TrimesterReportsSerializers(serializers.ModelSerializer):
    list_reports = ListReportsSerializers(source='listreports_set', many=True)

    class Meta:
        model = TrimesterReports
        fields = "__all__"
