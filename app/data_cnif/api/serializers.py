from rest_framework import serializers
from app.data_cnif.models import Dimension, DimensionIndicator, Frecuency, Indicator, Subtopic, Topic
from django.urls import reverse


class TopicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Topic
        fields = "__all__"

class SubTopicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subtopic
        fields = "__all__"

class DimensionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dimension
        fields = ['id', 'name']


class IndicatorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Indicator
        fields = "__all__"


class IndicatorSubtopicSerializer(serializers.ModelSerializer):
    subtopic = SubTopicSerializer()
    class Meta:
        model = Indicator
        fields = ['id', 'key', 'code', 'name', 'description','subtopic' ]

class DimensionIndicatorChartSerializer(serializers.ModelSerializer):
    indicator = serializers.CharField()
    dimension = serializers.CharField()
    value = serializers.DecimalField(10,2)
    indicator_date = serializers.DateField()
    source = serializers.CharField()
    frequency = serializers.CharField()
    type = serializers.CharField()
    date = serializers.SerializerMethodField()
    month = serializers.SerializerMethodField()
    year = serializers.SerializerMethodField()

    class Meta:
        model = Dimension
        fields = ['id', 'indicator', 'dimension', 'value', 'indicator_date', 'source', 'frequency', 'type'
                  , 'year', 'month', 'date']
    
    @classmethod
    def get_date(cls, obj):
        return obj["indicator_date"].strftime("%d/%m/%Y")

    @classmethod
    def get_year(cls, obj):
        return obj["indicator_date"].strftime("%y")

    @classmethod
    def get_month(cls, obj): 
        return obj["indicator_date"].strftime("%b")

class DimensionIndicatorChartMapSerializer(serializers.ModelSerializer):
    indicator = serializers.CharField()
    dimension = serializers.CharField()
    value = serializers.DecimalField(10,2)
    group = serializers.CharField()
    year = serializers.CharField()

    class Meta:
        model = Dimension
        fields = ['id', 'indicator', 'dimension', 'value', 'group', 'year']

    

class DimensionIndicatorSerializer(serializers.ModelSerializer):
    
    indicator = serializers.SerializerMethodField()
    dimension = serializers.SerializerMethodField()
    frequency = serializers.SerializerMethodField()
    source = serializers.SerializerMethodField()
    type = serializers.SerializerMethodField()
    date = serializers.SerializerMethodField()
    #month = serializers.SerializerMethodField()
    #year = serializers.SerializerMethodField()

    class Meta:
        model = DimensionIndicator
        fields = ['id', 'indicator','dimension', 'valueindicator01', 'valueindicator02', 'value'
                  , 'frequency', 'source', 'type','indicator_date',  'date' ]

    @classmethod
    def get_date(cls, obj):
        return obj.indicator_date.strftime("%d/%m/%Y")

    '''@classmethod
    def get_year(cls, obj):
        return obj.indicator_date.strftime("%y")'''

    '''@classmethod
    def get_month(cls, obj): 
        return obj.indicator_date.strftime("%b")'''
    
    @classmethod
    def get_dimension(cls, obj): 
        return obj.dimension.name
    
    @classmethod
    def get_indicator(cls, obj): 
        return obj.indicator.name
    
    @classmethod
    def get_source(cls, obj): 
        return obj.indicator.key
    
    @classmethod
    def get_frequency(cls, obj): 
        return obj.frecuency.name
    
    @classmethod
    def get_type(cls, obj): 
        return obj.typevalue.name

class DimensionIndicatorChartListYearsSerializer(serializers.ModelSerializer):
    year = serializers.SerializerMethodField()

    class Meta:
        model = Dimension
        fields = ['year']

    @classmethod
    def get_year(cls, obj):
        return obj

class DimensionDistinctSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dimension
        fields = ['id', 'name']

class FrequencyDistinctSerializer(serializers.ModelSerializer):
    class Meta:
        model = Frecuency
        fields = ['id', 'name']

class DimensionFilterDistinctSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dimension
        fields = ['name']