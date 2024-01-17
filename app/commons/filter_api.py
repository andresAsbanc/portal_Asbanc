from django_filters.rest_framework import FilterSet, filters

from app.stadisticts.models import Rates, TrimesterReports, ListReports, BankingReports, ListBankingReports
from app.banked_customers.models import TipsBanked
from app.no_banked_customers.models import TipsNoBanked
from app.mediacontents.models import Theme, Webinar, MediaContent, New, Event
from app.service.models import Services
from app.cms.models import Glossary


class GlossaryFilter(FilterSet):
    # term = filters.CharFilter(field_name='term')
    category = filters.CharFilter(field_name='category__name')

    class Meta:
        model = Glossary
        fields = ('category',)


class RatesFilter(FilterSet):
    year = filters.CharFilter(field_name='updated_date__year')
    month = filters.CharFilter(field_name='updated_date__month')

    class Meta:
        model = Rates
        fields = ('year', 'month')


class TrimesterReportsFilter(FilterSet):
    year = filters.CharFilter(field_name='updated_date__year')
    month = filters.CharFilter(field_name='updated_date__month')

    class Meta:
        model = TrimesterReports
        fields = ('year', 'month')


class ListReportsFilter(FilterSet):
    year = filters.CharFilter(field_name='year')
    trimester = filters.CharFilter(field_name='trimester')

    class Meta:
        model = ListReports
        fields = ('year', 'trimester')


class BankingReportsFilter(FilterSet):
    year = filters.CharFilter(field_name='updated_date__year')
    month = filters.CharFilter(field_name='updated_date__month')

    class Meta:
        model = BankingReports
        fields = ('year', 'month')


class ServicesFilter(FilterSet):
    year = filters.CharFilter(field_name='register_date__year')
    month = filters.CharFilter(field_name='register_date__month')
    seo_url = filters.CharFilter(field_name='seo_url')

    class Meta:
        model = Services
        fields = ('year', 'month', 'seo_url')


class ListBankingReportsFilter(FilterSet):
    year = filters.CharFilter(field_name='register_date__year')
    month = filters.CharFilter(field_name='register_date__month')
    seo_url = filters.CharFilter(field_name='seo_url')

    class Meta:
        model = ListBankingReports
        fields = ('year', 'month', 'seo_url')


class TipsBankedFilter(FilterSet):
    relevant = filters.BooleanFilter(field_name='relevant', lookup_expr='isnull')
    # theme = filters.CharFilter(field_name='theme')
    # sub_theme = filters.CharFilter(field_name='sub_theme')
    seo_url = filters.CharFilter(field_name='seo_url')

    class Meta:
        model = TipsBanked
        fields = ('relevant', 'seo_url')


class TipsNoBankedFilter(FilterSet):
    relevant = filters.BooleanFilter(field_name='relevant', lookup_expr='isnull')
    # theme = filters.CharFilter(field_name='theme')
    # sub_theme = filters.CharFilter(field_name='sub_theme')
    seo_url = filters.CharFilter(field_name='seo_url')

    class Meta:
        model = TipsNoBanked
        fields = ('relevant', 'seo_url')


class ThemeMediaContentFilter(FilterSet):
    webinar = filters.BooleanFilter(field_name='webinar', lookup_expr='in')
    event = filters.BooleanFilter(field_name='event', lookup_expr='in')

    class Meta:
        model = Theme
        fields = ('webinar', 'event')


class WebinarFilter(FilterSet):
    year = filters.CharFilter(field_name='register_date__year')
    month = filters.CharFilter(field_name='register_date__month')
    seo_url = filters.CharFilter(field_name='seo_url')
    theme = filters.CharFilter(field_name='theme__name')

    class Meta:
        model = Webinar
        fields = ('year', 'month', 'seo_url', 'theme')


class MediaContentFilter(FilterSet):
    seo_url = filters.CharFilter(field_name='seo_url')

    class Meta:
        model = MediaContent
        fields = ('seo_url',)


class NewFilter(FilterSet):
    year = filters.CharFilter(field_name='register_date__year')
    month = filters.CharFilter(field_name='register_date__month')
    seo_url = filters.CharFilter(field_name='seo_url')

    class Meta:
        model = New
        fields = ('year', 'month', 'seo_url')


class EventFilter(FilterSet):
    year = filters.CharFilter(field_name='register_date__year')
    month = filters.CharFilter(field_name='register_date__month')
    seo_url = filters.CharFilter(field_name='seo_url')
    theme = filters.CharFilter(field_name='theme__name')

    class Meta:
        model = Event
        fields = ('year', 'month', 'seo_url')
