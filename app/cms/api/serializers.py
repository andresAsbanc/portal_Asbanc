from rest_framework import serializers
from app.cms.models import (Home, HomeBanner, Contact, OtherPages, OtherPagesReclamations,
                            OtherPagesReclamationsService,
                            OtherPagesReclamationsServiceDetail, Glossary, Faq, FaqGroup, Question, PrivatePolicy,
                            Policy, Term, TermConditions, RateSimulations, Simulations, HeaderFooter, HeaderInternal,
                            FooterInternal, SocialNetwork, GlossaryCategory, GlossaryStartWith, SocialNetworkIcons)
from app.mediacontents.models import Event, Webinar, New, Theme
from app.commons.constants import EVENT, ACTIVE, FB, IG, TW, LK, YT, TL
from app.stadisticts.api.serializers import ListBankingReportsReducedHomeSerializers
from django.conf import settings


class SocialNetworkSerializer(serializers.ModelSerializer):
    logo_url = serializers.SerializerMethodField()

    @classmethod
    def get_logo_url(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.logo.url}' if obj.logo else ''
    
    class Meta:
        model = SocialNetwork
        fields = "__all__"


class FooterInternalSerializer(serializers.ModelSerializer):
    class Meta:
        model = FooterInternal
        fields = "__all__"


class HeaderInternalSerializer(serializers.ModelSerializer):
    class Meta:
        model = HeaderInternal
        fields = "__all__"


class HeaderFooterSerializer(serializers.ModelSerializer):
    header_internal = HeaderInternalSerializer(source='headerinternal_set', many=True)
    footer_internal = FooterInternalSerializer(source='footerinternal_set', many=True)
    social_network = SocialNetworkSerializer(source='socialnetwork_set', many=True)

    header_logo = serializers.SerializerMethodField()
    footer_logo = serializers.SerializerMethodField()

    @classmethod
    def get_header_logo(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.header_logo.url}' if obj.header_logo else ''

    @classmethod
    def get_footer_logo(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.footer_logo.url}' if obj.footer_logo else ''

    class Meta:
        model = HeaderFooter
        fields = "__all__"


class SimulationsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Simulations
        fields = "__all__"


class RateSimulationsSerializer(serializers.ModelSerializer):
    simulations = SimulationsSerializer(source='simulations_set', many=True)

    class Meta:
        model = RateSimulations
        fields = "__all__"


class TermSerializer(serializers.ModelSerializer):
    class Meta:
        model = Term
        fields = "__all__"


class TermConditionsSerializer(serializers.ModelSerializer):
    term = TermSerializer(source='term_set', many=True)

    class Meta:
        model = TermConditions
        fields = "__all__"


class PolicySerializer(serializers.ModelSerializer):
    class Meta:
        model = Policy
        fields = "__all__"


class PrivatePolicySerializer(serializers.ModelSerializer):
    policy = PolicySerializer(source='policy_set', many=True)

    class Meta:
        model = PrivatePolicy
        fields = "__all__"


class FaqGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = FaqGroup
        fields = '__all__'


class QuestionSerializer(serializers.ModelSerializer):
    group = FaqGroupSerializer()

    class Meta:
        model = Question
        fields = "__all__"


class FaqSerializer(serializers.ModelSerializer):
    questions = QuestionSerializer(source='question_set', many=True)

    class Meta:
        model = Faq
        fields = "__all__"


class GlossaryStartWithSerializer(serializers.ModelSerializer):
    class Meta:
        model = GlossaryStartWith
        fields = "__all__"


class GlossarySerializer(serializers.ModelSerializer):
    class Meta:
        model = Glossary
        fields = "__all__"


class OtherPagesReclamationsServiceDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = OtherPagesReclamationsServiceDetail
        fields = "__all__"


class OtherPagesReclamationsServiceSerializer(serializers.ModelSerializer):
    groups = OtherPagesReclamationsServiceDetailSerializer(source='otherpagesreclamationsservicedetail_set', many=True)

    class Meta:
        model = OtherPagesReclamationsService
        fields = "__all__"


class OtherPagesReclamationsSerializer(serializers.ModelSerializer):
    services = OtherPagesReclamationsServiceSerializer(source='otherpagesreclamationsservice_set', many=True)

    class Meta:
        model = OtherPagesReclamations
        fields = "__all__"


class OtherPagesSerializer(serializers.ModelSerializer):
    reclamations = OtherPagesReclamationsSerializer(source='otherpagesreclamations_set', many=True)
    tagging_first = serializers.SerializerMethodField()
    tagging = serializers.SerializerMethodField()
    webinar_label = serializers.SerializerMethodField()
    event_label = serializers.SerializerMethodField()

    @classmethod
    def get_tagging(cls, obj):
        tagging = FaqGroup.objects.all().values_list('name', flat=True)
        return '|'.join(tagging)

    @classmethod
    def get_tagging_first(cls, obj):
        category = GlossaryCategory.objects.all().values_list('name', flat=True)
        return '|'.join(category)

    @classmethod
    def get_webinar_label(cls, obj):
        obj_list = Theme.objects.filter(webinar=True)
        if obj_list:
            return obj_list.first().name
        return 'Webinar'

    @classmethod
    def get_event_label(cls, obj):
        obj_list = Theme.objects.filter(event=True)
        if obj_list:
            return obj_list.first().name
        return 'Evento'

    class Meta:
        model = OtherPages
        fields = "__all__"


class ContactSerializer(serializers.ModelSerializer):
    register_date = serializers.DateField(
        label=u'Fecha',
    )

    origin = serializers.CharField(
        label=u'Fuente',
    )

    title = serializers.CharField(
        label=u'Título',
    )

    motive = serializers.CharField(
        label=u'Motivo'
    )

    comment = serializers.CharField(
        label=u'Comentario'
    )

    state = serializers.CharField(
        label=u'Estado',
    )

    name = serializers.CharField(
        label=u'Nombres'
    )

    mobile = serializers.CharField(
        label=u'Teléfono',
    )

    email = serializers.EmailField(
        label=u'Correo'
    )

    def create(self, validated_data):
        contact_obj = {
            'register_date': validated_data.get('register_date'),
            'origin': validated_data.get('origin'),
            'origin_id': validated_data.get('origin_id'),
            'title': validated_data.get('title'),
            'motive': validated_data.get('motive'),
            'comment': validated_data.get('comment'),
            'state': validated_data.get('state'),
            'name': validated_data.get('name'),
            'mobile': validated_data.get('mobile'),
            'email': validated_data.get('email'),
        }

        contact = Contact.objects.create(**contact_obj)

        return contact

    class Meta:
        model = Contact
        fields = '__all__'


class HomeBannerSerializer(serializers.ModelSerializer):
    image_desktop = serializers.SerializerMethodField()
    image_mobile = serializers.SerializerMethodField()

    @classmethod
    def get_image_desktop(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image_desktop.url}' if obj.image_desktop else ''

    @classmethod
    def get_image_mobile(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image_mobile.url}' if obj.image_mobile else ''

    class Meta:
        model = HomeBanner
        fields = '__all__'


class HomeSerializer(serializers.ModelSerializer):
    banners = HomeBannerSerializer(source='homebanner_set', many=True)
    event_document_one_event = serializers.SerializerMethodField()
    event_document_two_event = serializers.SerializerMethodField()
    banking_report = ListBankingReportsReducedHomeSerializers()
    news_report = serializers.SerializerMethodField()
    bank_report = serializers.SerializerMethodField()

    @classmethod
    def get_news_report(cls, obj):
        # news = New.objects.filter(is_active=ACTIVE, my_order__isnull=False).order_by('my_order', '-register_date')[:3]
        news_list = list()
        if obj.news1:
            new = obj.news1
            news_list.append({
                        "seo_url": f'{new.seo_url}',
                        "title": new.title,
                        "horizontal_image": f'{settings.BASE_URL_FRONTEND}/{new.horizontal_image.url}',
                        "vertical_image": f'{settings.BASE_URL_FRONTEND}/{new.vertical_image.url}',
                        "resumen": new.description,
                        'register_date': new.register_date
                    })
        
        if obj.news2:
            new = obj.news2
            news_list.append({
                        "seo_url": f'{new.seo_url}',
                        "title": new.title,
                        "horizontal_image": f'{settings.BASE_URL_FRONTEND}/{new.horizontal_image.url}',
                        "vertical_image": f'{settings.BASE_URL_FRONTEND}/{new.vertical_image.url}',
                        "resumen": new.description,
                        'register_date': new.register_date
                    })
            
        if obj.news3:
            new = obj.news3
            news_list.append({
                        "seo_url": f'{new.seo_url}',
                        "title": new.title,
                        "horizontal_image": f'{settings.BASE_URL_FRONTEND}/{new.horizontal_image.url}',
                        "vertical_image": f'{settings.BASE_URL_FRONTEND}/{new.vertical_image.url}',
                        "resumen": new.description,
                        'register_date': new.register_date
                    })

        return news_list

    @classmethod
    def get_bank_report(cls, obj):
        report_list = list()
        for item in [obj.banking_report, obj.banking_report2, obj.banking_report3]:
            if item:
                report_list.append({
                            "seo_url": f'{item.seo_url}',
                            "title": item.title,
                            "horizontal_image": f'{settings.BASE_URL_FRONTEND}/{item.file.url}',
                            "vertical_image": f'{settings.BASE_URL_FRONTEND}/{item.file.url}',
                            "resumen": item.sub_title,
                            'register_date': item.register_date
                        })

        return report_list

    @classmethod
    def get_event_document_one_event(cls, obj):
        instance = obj
        content_one = ''
        if instance.type_one and instance.event_document_one_event:
            if instance.type_one == EVENT:
                content_one = Event.objects.filter(id=int(instance.event_document_one_event))
            else:
                content_one = Webinar.objects.filter(id=int(instance.event_document_one_event))
            content_one = content_one.last()
            register_date = None
            if content_one:
                if instance.type_one != EVENT:
                    if content_one.webinardetail_set.exists():
                        register_date = content_one.webinardetail_set.first().register_date
                elif instance.type_one == EVENT:
                    if content_one.eventprogram_set.exists():
                        if content_one.eventprogram_set.first().eventprogramday_set.exists():
                            register_date = content_one.eventprogram_set.first().eventprogramday_set.first().register_date
        catalogue_image = None
        if content_one:
            if instance.type_one != EVENT:
                if content_one.webinarbanner_set.exists():
                    catalogue_image = content_one.webinarbanner_set.last().image.url
            elif instance.type_one == EVENT:
                if content_one.eventbanner_set.exists():
                    catalogue_image = content_one.eventbanner_set.last().image.url
        if content_one:
            return {
                'register_date': register_date,
                'seo_url': f'{content_one.seo_url}',
                'title': content_one.title,
                'main_image': f'{settings.BASE_URL_FRONTEND}{content_one.main_image.url}',
                'catalogue_image': f'{settings.BASE_URL_FRONTEND}{catalogue_image}',
                'text': content_one.description if instance.type_one != EVENT else content_one.description
            }
        else:
            return {
                'register_date': None,
                'seo_url': None,
                'title': None,
                'main_image': None,
                'catalogue_image': None,
                'text': None,
            }

    @classmethod
    def get_event_document_two_event(cls, obj):
        instance = obj
        content_two = ''
        if instance.type_two and instance.event_document_two_event:
            if instance.type_two == EVENT:
                content_two = Event.objects.filter(id=int(instance.event_document_two_event))
                content_two = content_two.last()
            else:
                if instance.event_document_two_event:
                    content_two = Webinar.objects.filter(id=int(instance.event_document_two_event))
                    content_two = content_two.last()
        register_date = None
        if content_two:
            if instance.type_two != EVENT:
                if content_two.webinardetail_set.exists():
                    register_date = content_two.webinardetail_set.first().register_date
            elif instance.type_two == EVENT:
                if content_two.eventprogram_set.exists():
                    if content_two.eventprogram_set.first().eventprogramday_set.exists():
                        register_date = content_two.eventprogram_set.first().eventprogramday_set.first().register_date

        catalogue_image = None
        if content_two:
            if instance.type_two != EVENT:
                if content_two.webinarbanner_set.exists():
                    catalogue_image = content_two.webinarbanner_set.last().image.url
            elif instance.type_two == EVENT:
                if content_two.eventbanner_set.exists():
                    catalogue_image = content_two.eventbanner_set.last().image.url
        if content_two:
            return {
                'register_date': register_date,
                'seo_url': f'{content_two.seo_url}',
                'title': content_two.title,
                'main_image': f'{settings.BASE_URL_FRONTEND}{content_two.main_image.url}',
                'catalogue_image': f'{settings.BASE_URL_FRONTEND}{catalogue_image}',
                'text': content_two.description if instance.type_two != EVENT else content_two.description
            }
        else:
            return {
                'register_date': None,
                'seo_url': None,
                'title': None,
                'main_image': None,
                'catalogue_image': None,
                'text': None,
            }

    class Meta:
        model = Home
        fields = '__all__'


class SocialMediaIconsSerializer(serializers.ModelSerializer):
    telegram_logo = serializers.SerializerMethodField()
    facebook_logo = serializers.SerializerMethodField()
    instagram_logo = serializers.SerializerMethodField()
    twitter_logo = serializers.SerializerMethodField()
    linkedin_logo = serializers.SerializerMethodField()
    youtube_logo = serializers.SerializerMethodField()

    @classmethod
    def get_telegram_logo(cls, obj):
        icon = SocialNetworkIcons.objects.filter(option=TL).first()  # Get the first record if it exists
        return f'{settings.BASE_URL_FRONTEND}{icon.logo.url}' if icon and icon.logo else ''

    @classmethod
    def get_facebook_logo(cls, obj):
        icon = SocialNetworkIcons.objects.filter(option=FB).first()  # Get the first record if it exists
        return f'{settings.BASE_URL_FRONTEND}{icon.logo.url}' if icon and icon.logo else ''

    @classmethod
    def get_instagram_logo(cls, obj):
        icon = SocialNetworkIcons.objects.filter(option=IG).first()  # Get the first record if it exists
        return f'{settings.BASE_URL_FRONTEND}{icon.logo.url}' if icon and icon.logo else ''

    @classmethod
    def get_twitter_logo(cls, obj):
        icon = SocialNetworkIcons.objects.filter(option=TW).first()  # Get the first record if it exists
        return f'{settings.BASE_URL_FRONTEND}{icon.logo.url}' if icon and icon.logo else ''

    @classmethod
    def get_linkedin_logo(cls, obj):
        icon = SocialNetworkIcons.objects.filter(option=LK).first()  # Get the first record if it exists
        return f'{settings.BASE_URL_FRONTEND}{icon.logo.url}' if icon and icon.logo else ''

    @classmethod
    def get_youtube_logo(cls, obj):
        icon = SocialNetworkIcons.objects.filter(option=YT).first()  # Get the first record if it exists
        return f'{settings.BASE_URL_FRONTEND}{icon.logo.url}' if icon and icon.logo else ''

    
    class Meta:
        model = Home
        fields = '__all__'
