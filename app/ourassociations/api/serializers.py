from rest_framework import serializers
from app.ourassociations.models import (OurAssociations, Beginning, ListAssociations, OurHistories, OurMemories,
                                        OurAssociationsExtra, Regulations, ListRegulations, UnionActivities,
                                        ListCommitteeStrategy, ListManager, ListCovenantsPeru, ListCovenantsExternal,
                                        Associations)
from django.conf import settings


class OurAssociationsExtraSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()
    file = serializers.SerializerMethodField()

    @classmethod
    def get_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image.url}' if obj.image else ''

    @classmethod
    def get_file(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.file.url}' if obj.file else ''

    class Meta:
        model = OurAssociationsExtra
        fields = '__all__'


class BeginningSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()
    file = serializers.SerializerMethodField()

    @classmethod
    def get_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image.url}' if obj.image else ''

    @classmethod
    def get_file(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.file.url}' if obj.file else ''

    class Meta:
        model = Beginning
        fields = '__all__'


class AssociationsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Associations
        fields = "__all__"


class ListAssociationsSerializer(serializers.ModelSerializer):
    logo = serializers.SerializerMethodField()

    @classmethod
    def get_logo(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.logo.url}' if obj.logo else ''

    class Meta:
        model = ListAssociations
        fields = '__all__'


class OurHistoriesSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    @classmethod
    def get_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image.url}' if obj.image else ''

    class Meta:
        model = OurHistories
        fields = '__all__'


class OurMemoriesSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()
    file = serializers.SerializerMethodField()

    @classmethod
    def get_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image.url}' if obj.image else ''

    @classmethod
    def get_file(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.file.url}' if obj.file else ''

    class Meta:
        model = OurMemories
        fields = '__all__'


class OurAssociationsSerializer(serializers.ModelSerializer):
    beginning = BeginningSerializer(source='beginning_set', many=True, label=u'principios')
    ourassociationsextra = OurAssociationsExtraSerializer(source='ourassociationsextra_set', many=True, label='extra')
    associations = AssociationsSerializer(source='associations_set', many=True, label=u'asociados')
    listassociations = ListAssociationsSerializer(source='listassociations_set', many=True, label='lista_asociados')
    ourhistories = OurHistoriesSerializer(source='ourhistories_set', many=True, label='nuestra_historia')
    ourmemories = OurMemoriesSerializer(source='ourmemories_set', many=True, label='nuestras_memorias')

    image = serializers.SerializerMethodField()

    @classmethod
    def get_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image.url}' if obj.image else ''

    class Meta:
        model = OurAssociations
        fields = "__all__"


class ListRegulationsSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    @classmethod
    def get_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image.url}' if obj.image else ''

    class Meta:
        model = ListRegulations
        fields = "__all__"


class RegulationsSerializer(serializers.ModelSerializer):
    list_regulations = ListRegulationsSerializer(source='listregulations_set', many=True)

    class Meta:
        model = Regulations
        fields = "__all__"


class ListCovenantsExternalSerializer(serializers.ModelSerializer):
    class Meta:
        model = ListCovenantsExternal
        fields = "__all__"


class ListCovenantsPeruSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    @classmethod
    def get_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image.url}' if obj.image else ''

    class Meta:
        model = ListCovenantsPeru
        fields = "__all__"


class ListManagerSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    @classmethod
    def get_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image.url}' if obj.image else ''
    class Meta:
        model = ListManager
        fields = "__all__"


class ListCommitteeStrategySerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    @classmethod
    def get_image(cls, obj):
        return f'{settings.BASE_URL_FRONTEND}{obj.image.url}' if obj.image else ''

    class Meta:
        model = ListCommitteeStrategy
        fields = "__all__"


class UnionActivitiesSerializer(serializers.ModelSerializer):
    list_covenants_external = ListCovenantsExternalSerializer(source='listcovenantsexternal_set', many=True)
    list_covenants_peru = ListCovenantsPeruSerializer(source='listcovenantsperu_set', many=True)
    list_manager = ListManagerSerializer(source='listmanager_set', many=True)
    list_committee_strategy = ListCommitteeStrategySerializer(source='listcommitteestrategy_set', many=True)

    file_good_practices = serializers.SerializerMethodField()

    @classmethod
    def get_file_good_practices(cls, obj):
        return {obj.file_good_practices}

    class Meta:
        model = UnionActivities
        fields = "__all__"
