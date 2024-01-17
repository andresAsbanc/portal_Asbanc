from rest_framework import generics
from app.banked_customers.models import (ThemesBanked, SubThemeBanked, TipsBanked)
from .serializers import ThemeBankedSerializer, SubThemeBankedSerializer, TipsBankedSerializers

from app.commons.constants import ACTIVE
from app.commons.filter_api import TipsBankedFilter

from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from django.db.models import Q


class ThemeBankedListView(generics.ListAPIView):
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    queryset = ThemesBanked.objects.filter(is_active=ACTIVE)
    serializer_class = ThemeBankedSerializer


class SubThemeBankedListView(generics.ListAPIView):
    serializer_class = SubThemeBankedSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']

    def get_queryset(self):
        theme = self.request.GET.get('theme')
        return SubThemeBanked.objects.filter(is_active=ACTIVE, theme_id=int(theme))


class TipsBankedListView(generics.ListAPIView):
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    serializer_class = TipsBankedSerializers
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = TipsBankedFilter

    def get_last(self, qfilter, theme, sub_theme, queryset, last):
        qfilter.add(Q(relevant__isnull=False, ), qfilter.connector)
        if theme or sub_theme:
            queryset = queryset.filter(qfilter).order_by('relevant')[:int(last)]
        else:
            queryset = queryset.filter(qfilter).order_by('-register_date', 'relevant')[:int(last)]
        return queryset

    def get_queryset(self):
        queryset = TipsBanked.objects.filter(is_active=ACTIVE).order_by('-id')
        request = self.request
        avoid_seo_url = request.GET.get('avoid_seo_url')
        qfilter = Q(id__isnull=False)
        last = request.GET.get('last')
        end = request.GET.get('end')
        theme = request.GET.get('theme')
        sub_theme = request.GET.get('sub_theme')

        if avoid_seo_url:
            qfilter.add(~Q(seo_url=avoid_seo_url, ), qfilter.connector)

        if theme:
            qfilter.add(Q(theme=int(theme), ), qfilter.connector)

        if sub_theme:
            qfilter.add(Q(sub_theme=int(sub_theme), ), qfilter.connector)

        if last:
            return self.get_last(qfilter, theme, sub_theme, queryset, last)
        elif end:
            if theme or sub_theme:
                qfilter.add(Q(relevant__isnull=True, ), qfilter.connector)
                queryset = queryset.filter(qfilter).order_by('-register_date', 'relevant')
            else:
                queryset = queryset.filter(qfilter, )
                avoid = self.get_last(qfilter, theme, sub_theme, queryset, end).values_list('id', flat=True)
                queryset = queryset.filter(~Q(id__in=avoid), ).order_by('-register_date', 'relevant')
            return queryset
        else:
            return queryset.filter(qfilter).order_by('-register_date', 'relevant')
