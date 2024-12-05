from abc import ABC
from rest_framework import serializers
from app.mediacontents.models import (Theme, EventWebinar, Webinar, WebinarBanner, WebinarDetail, WebinarSponsors,
                                      WebinarSpeakers, WebinarRegister, WebinarFAQ, WebinarContact, MediaContent,
                                      MediaContentJournalist, MediaContentJournalistSpokesman,
                                      MediaContentJournalistSpokesmanImage, MediaContentJournalistPhoto,
                                      MediaContentJournalistVideo, MediaContentContact, New, ContentTextSeventhNew,
                                      ContentTextSixthNew, ContentTextFifthNew, ContentTextFourthNew,
                                      ContentTextThirdNew, ContentTextFirstNew,
                                      ContentTextSecondNew, ContentGalleryThirdNew,
                                      ContentGalleryFourthNew,
                                      ContentGallerySecondNew, ContentGalleryFirstNew,
                                      ContentTextImageFirstNew,
                                      ContentImageNew, ContentVideoNew, ContentTextImageSecondNew,
                                      ContentGalleryFifthNew, ContentImageTextNew, ContentMediaFirstNew,
                                      Event, EventBanner,
                                      EventInformation, EventProgram, EventProgramDay, EventProgramDaySchedule,
                                      EventProgramDayScheduleDetail, EventInscription, EventInscriptionTariff,
                                      EventSponsors, EventSponsorsDetail, EventSponsorsList, EventContact,
                                      EventRegister, EventRegisterCustomers, EventInformationTagging,
                                      EventInformationTaggingFirst, EventInformationTaggingSecond, WebinarDetailTagging,
                                      WebinarRegisterTaggingFirst, WebinarRegisterTaggingSecond
                                      )
from app.commons.supports import get_template_fields as Spr_get_template_fields
from django.conf import settings


class EventRegisterCustomersSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventRegisterCustomers
        fields = "__all__"


class EventRegisterSerializer(serializers.ModelSerializer):
    customers = EventRegisterCustomersSerializer(many=True, source='eventregistercustomers_set')

    def create(self, validated_data):
        customers = validated_data.get('eventregistercustomers_set')
        del validated_data['eventregistercustomers_set']
        event_register = EventRegister(**validated_data)
        event_register.save()

        for customer in customers:
            customer['event_register'] = event_register
            cr = EventRegisterCustomers(**customer)
            cr.save()

        return event_register

    class Meta:
        model = EventRegister
        fields = '__all__'


class EventContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventContact
        fields = '__all__'


class EventSponsorsListSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    @classmethod
    def get_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image.url}' if obj.image else ''

    class Meta:
        model = EventSponsorsList
        fields = '__all__'


class EventSponsorsDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventSponsorsDetail
        fields = '__all__'


class EventSponsorsSerializer(serializers.ModelSerializer):
    detail = EventSponsorsDetailSerializer(source='eventsponsorsdetail_set', many=True)
    list = EventSponsorsListSerializer(source='eventsponsorslist_set', many=True)

    class Meta:
        model = EventSponsors
        fields = '__all__'


class EventInscriptionTariffSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventInscriptionTariff
        fields = '__all__'


class EventInscriptionSerializer(serializers.ModelSerializer):
    tariff = EventInscriptionTariffSerializer(source='eventinscriptiontariff_set', many=True)

    class Meta:
        model = EventInscription
        fields = '__all__'


class EventProgramDayScheduleDetailSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()
    icon = serializers.SerializerMethodField()

    @classmethod
    def get_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image.url}' if obj.image else ''

    @classmethod
    def get_icon(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.icon.url}' if obj.icon else ''

    class Meta:
        model = EventProgramDayScheduleDetail
        fields = "__all__"


class EventProgramDayScheduleSerializer(serializers.ModelSerializer):
    detail = EventProgramDayScheduleDetailSerializer(source='eventprogramdayscheduledetail_set', many=True)

    class Meta:
        model = EventProgramDaySchedule
        fields = "__all__"


class OrderingBySerializer(serializers.ListSerializer, ABC):

    def to_representation(self, data):
        data = data.all().order_by('register_date')
        return super().to_representation(data)


class EventProgramDaySerializer(serializers.ModelSerializer):
    schedule = EventProgramDayScheduleSerializer(source='eventprogramdayschedule_set', many=True)

    class Meta:
        model = EventProgramDay
        fields = "__all__"
        list_serializer_class = OrderingBySerializer


class EventProgramSerializer(serializers.ModelSerializer):
    day = EventProgramDaySerializer(source='eventprogramday_set', many=True)

    class Meta:
        model = EventProgram
        fields = "__all__"


class EventInformationSerializer(serializers.ModelSerializer):
    image_benefit = serializers.SerializerMethodField()
    image_structure = serializers.SerializerMethodField()

    tagging = serializers.SerializerMethodField()
    tagging_benefit = serializers.SerializerMethodField()
    tagging_structure = serializers.SerializerMethodField()

    @classmethod
    def get_tagging(cls, obj):
        tagging = EventInformationTagging.objects.filter(event=obj.event).values_list('name', flat=True)
        return '|'.join(tagging)

    @classmethod
    def get_tagging_benefit(cls, obj):
        tagging = EventInformationTaggingFirst.objects.filter(event=obj.event).values_list('name', flat=True)
        return '|'.join(tagging)

    @classmethod
    def get_tagging_structure(cls, obj):
        tagging = EventInformationTaggingSecond.objects.filter(event=obj.event).values_list('name', flat=True)
        return '|'.join(tagging)

    @classmethod
    def get_image_benefit(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image_benefit.url}' if obj.image_benefit else ''

    @classmethod
    def get_image_structure(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image_structure.url}' if obj.image_structure else ''

    class Meta:
        model = EventInformation
        fields = "__all__"


class EventBannerSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    @classmethod
    def get_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image.url}' if obj.image else ''

    class Meta:
        model = EventBanner
        fields = "__all__"


class EventBaseSerializer(serializers.ModelSerializer):
    main_image = serializers.SerializerMethodField()

    # catalogue_image = serializers.SerializerMethodField()

    @classmethod
    def get_main_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.main_image.url}' if obj.main_image else ''

    # @classmethod
    # def get_catalogue_image(cls, obj):
    #     return f'{settings.BASE_URL_FRONTEND}{obj.catalogue_image.url}' if obj.catalogue_image else ''

    class Meta:
        model = Event
        fields = "__all__"


class EventSerializer(EventBaseSerializer):
    banner = EventBannerSerializer(source='eventbanner_set', many=True)
    information = EventInformationSerializer(source=u'eventinformation_set', many=True)
    program = EventProgramSerializer(source=u'eventprogram_set', many=True)
    inscription = EventInscriptionSerializer(source='eventinscription_set', many=True)
    sponsor = EventSponsorsSerializer(source='eventsponsors_set', many=True)
    contact = EventContactSerializer(source='eventcontact_set', many=True)

    main_image = serializers.SerializerMethodField()
    seo_image = serializers.SerializerMethodField()
    final_date = serializers.SerializerMethodField()

    @classmethod
    def get_seo_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.seo_image.url}' if obj.seo_image else ''

    # catalogue_image = serializers.SerializerMethodField()

    @classmethod
    def get_main_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.main_image.url}' if obj.main_image else ''

    @classmethod
    def get_final_date(cls, obj):
        return obj.get_last_register_date()

    # @classmethod
    # def get_catalogue_image(cls, obj):
    #     return f'{settings.BASE_URL_FRONTEND}{obj.catalogue_image.url}' if obj.catalogue_image else ''

    class Meta:
        model = Event
        fields = "__all__"


class EventListSerializer(EventBaseSerializer):
    month = serializers.SerializerMethodField()
    information = EventInformationSerializer(source=u'eventinformation_set', many=True)
    register_date = serializers.SerializerMethodField()

    @classmethod
    def get_register_date(cls, obj):
        return obj.register_date_internalv2

    @classmethod
    def get_month(cls, obj):
        return obj.register_date.strftime("%m")


class ContentMediaFirstNewSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    @classmethod
    def get_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image.url}' if obj.image else ''

    class Meta:
        model = ContentMediaFirstNew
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
        model = ContentImageTextNew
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
        model = ContentTextImageFirstNew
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
        model = ContentTextImageSecondNew
        fields = '__all__'


class ContentVideoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentVideoNew
        fields = '__all__'


class ContentImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentImageNew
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
        model = ContentGalleryFirstNew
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
        model = ContentGallerySecondNew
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
        model = ContentGalleryThirdNew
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
        model = ContentGalleryFourthNew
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
        model = ContentGalleryFifthNew
        fields = '__all__'


class ContentTextFirstSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextFirstNew
        fields = '__all__'


class ContentTextSecondSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextSecondNew
        fields = '__all__'


class ContentTextThirdSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextThirdNew
        fields = '__all__'


class ContentTextFourthSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextFourthNew
        fields = '__all__'


class ContentTextFifthSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextFifthNew
        fields = '__all__'


class ContentTextSixthSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextSixthNew
        fields = '__all__'


class ContentTextSeventhSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentTextSeventhNew
        fields = '__all__'


class NewBaseSerializer(serializers.ModelSerializer):
    horizontal_image = serializers.SerializerMethodField()
    vertical_image = serializers.SerializerMethodField()

    @classmethod
    def get_horizontal_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.horizontal_image.url}' if obj.horizontal_image else ''

    @classmethod
    def get_vertical_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.vertical_image.url}' if obj.vertical_image else ''

    class Meta:
        model = New
        fields = "__all__"


class NewListSerializer(NewBaseSerializer):
    pass


class NewSerializer(NewBaseSerializer):
    template_fields = serializers.SerializerMethodField()

    text_content_first = ContentTextFirstSerializer(source='contenttextfirstnew_set', many=True)
    gallery_content_first = ContentGalleryFirstSerializer(source='contentgalleryfirstnew_set', many=True)
    text_image_first = ContentTextImageFirstSerializer(source='contenttextimagefirstnew_set', many=True)
    text_content_second = ContentTextSecondSerializer(source='contenttextsecondnew_set', many=True)
    gallery_content_second = ContentGallerySecondSerializer(source='contentgallerysecondnew_set', many=True)
    image_text_content = ContentImageTextSerializer(source='contentimagetextnew_set', many=True)
    text_image_second = ContentTextImageSecondSerializer(source='contenttextimagesecondnew_set', many=True)
    text_content_third = ContentTextThirdSerializer(source='contenttextthirdnew_set', many=True)
    gallery_content_third = ContentGalleryThirdSerializer(source='contentgallerythirdnew_set', many=True)
    text_content_fourth = ContentTextFourthSerializer(source='contenttextfourthnew_set', many=True)
    gallery_content_fourth = ContentGalleryFourthSerializer(source='contentgalleryfourthnew_set', many=True)
    text_content_fifth = ContentTextFifthSerializer(source='contenttextfifthnew_set', many=True)
    gallery_content_fifth = ContentGalleryFifthSerializer(source='contentgalleryfifthnew_set', many=True)
    text_content_sixth = ContentTextSixthSerializer(source='contenttextsixthnew_set', many=True)
    text_content_seventh = ContentTextSeventhSerializer(source='contenttextseventhnew_set', many=True)
    media_content_first = ContentMediaFirstNewSerializer(source='contentmediafirstnew_set', many=True)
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


class MediaContentContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = MediaContentContact
        fields = "__all__"


class MediaContentJournalistVideoSerializer(serializers.ModelSerializer):
    video = serializers.SerializerMethodField()

    @classmethod
    def get_video(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.video.url}' if obj.video else ''

    class Meta:
        model = MediaContentJournalistVideo
        fields = "__all__"


class MediaContentJournalistPhotoSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    @classmethod
    def get_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image.url}' if obj.image else ''

    class Meta:
        model = MediaContentJournalistPhoto
        fields = "__all__"


class MediaContentJournalistSpokesmanImageSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    @classmethod
    def get_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image.url}' if obj.image else ''

    class Meta:
        model = MediaContentJournalistSpokesmanImage
        fields = "__all__"


class MediaContentJournalistSpokesmanSerializer(serializers.ModelSerializer):
    images = serializers.SerializerMethodField()
    images_spokesman = MediaContentJournalistSpokesmanImageSerializer(source="mediacontentjournalistspokesmanimage_set",
                                                                      many=True)
    biography = serializers.SerializerMethodField()

    @classmethod
    def get_biography(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.biography.url}' if obj.biography else ''

    @classmethod
    def get_images(cls, obj):
        """
                method to get images
        """
        images_dict = [img.image.url for img in MediaContentJournalistSpokesmanImage.objects.filter(journalist=obj.id)]
        return images_dict

    class Meta:
        model = MediaContentJournalistSpokesman
        fields = "__all__"


class MediaContentJournalistSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    @classmethod
    def get_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image.url}' if obj.image else ''

    class Meta:
        model = MediaContentJournalist
        fields = "__all__"


class MediaContentBaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = MediaContent
        fields = "__all__"


class MediaContentListSerializer(MediaContentBaseSerializer):
    pass


class MediaContentSerializer(MediaContentBaseSerializer):
    journalist = MediaContentJournalistSerializer(source='mediacontentjournalist_set', many=True)
    journalist_spokesman = MediaContentJournalistSpokesmanSerializer(source='mediacontentjournalistspokesman_set',
                                                                     many=True)
    journalist_photo = MediaContentJournalistPhotoSerializer(source='mediacontentjournalistphoto_set', many=True)
    journalist_video = MediaContentJournalistVideoSerializer(source='mediacontentjournalistvideo_set', many=True)
    contact = MediaContentContactSerializer(source='mediacontentcontact_set', many=True)


class ThemeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Theme
        fields = "__all__"


class EventWebinarSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventWebinar
        fields = "__all__"


class WebinarBannerSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    @classmethod
    def get_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image.url}' if obj.image else ''

    class Meta:
        model = WebinarBanner
        fields = "__all__"


class WebinarDetailSerializer(serializers.ModelSerializer):
    tagging = serializers.SerializerMethodField()

    @classmethod
    def get_tagging(cls, obj):
        tagging = WebinarDetailTagging.objects.filter(webinar=obj.webinar).values_list('name', flat=True)
        return '|'.join(tagging)

    class Meta:
        model = WebinarDetail
        fields = "__all__"


class WebinarSponsorsSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    @classmethod
    def get_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image.url}' if obj.image else ''

    class Meta:
        model = WebinarSponsors
        fields = "__all__"


class WebinarSpeakersSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    @classmethod
    def get_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image.url}' if obj.image else ''

    class Meta:
        model = WebinarSpeakers
        fields = "__all__"


class WebinarRegisterSerializer(serializers.ModelSerializer):
    image_first = serializers.SerializerMethodField()
    image_second = serializers.SerializerMethodField()

    tagging_first = serializers.SerializerMethodField()
    tagging_second = serializers.SerializerMethodField()

    @classmethod
    def get_tagging_first(cls, obj):
        tagging = WebinarRegisterTaggingFirst.objects.filter(webinar=obj.webinar).values_list('name', flat=True)
        return '|'.join(tagging)

    @classmethod
    def get_tagging_second(cls, obj):
        tagging = WebinarRegisterTaggingSecond.objects.filter(webinar=obj.webinar).values_list('name', flat=True)
        return '|'.join(tagging)

    @classmethod
    def get_image_first(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image_first.url}' if obj.image_first else ''

    @classmethod
    def get_image_second(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image_second.url}' if obj.image_second else ''

    class Meta:
        model = WebinarRegister
        fields = "__all__"


class WebinarFAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = WebinarFAQ
        fields = "__all__"


class WebinarContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = WebinarContact
        fields = "__all__"


class WebinarSerializer(serializers.ModelSerializer):
    webinar_banner = WebinarBannerSerializer(source='webinarbanner_set', many=True)
    webinar_detail = WebinarDetailSerializer(source='webinardetail_set', many=True)
    webinar_sponsors = WebinarSponsorsSerializer(source='webinarsponsors_set', many=True)
    webinar_speakers = WebinarSpeakersSerializer(source='webinarspeakers_set', many=True)
    webinar_register = WebinarRegisterSerializer(source='webinarregister_set', many=True)
    webinar_faq = WebinarFAQSerializer(source='webinarfaq_set', many=True)
    webinar_contact = WebinarContactSerializer(source='webinarcontact_set', many=True)
    month = serializers.SerializerMethodField()
    main_image = serializers.SerializerMethodField()
    register_date = serializers.SerializerMethodField()
    seo_image = serializers.SerializerMethodField()

    @classmethod
    def get_seo_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.seo_image.url}' if obj.seo_image else ''

    @classmethod
    def get_register_date(cls, obj):
        return obj.register_date_internalv2

    @classmethod
    def get_main_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.main_image.url}' if obj.main_image else ''

    @classmethod
    def get_month(cls, obj):
        return obj.register_date.strftime("%m")

    class Meta:
        model = Webinar
        fields = "__all__"
