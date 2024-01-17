from rest_framework import generics
from app.mediacontents.models import Theme, EventWebinar, Webinar, MediaContent, New, Event, EventRegister
from django_filters.rest_framework import DjangoFilterBackend
from app.commons.filter_api import ThemeMediaContentFilter, WebinarFilter, MediaContentFilter, NewFilter, EventFilter
from app.mediacontents.api.serializers import (WebinarSerializer, EventWebinarSerializer, ThemeSerializer,
                                               MediaContentSerializer, MediaContentListSerializer, NewListSerializer,
                                               NewSerializer, EventSerializer, EventListSerializer,
                                               EventRegisterSerializer)
from rest_framework import filters
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from app.commons.constants import ACTIVE
from django.db.models import Q


class EventRegisterView(generics.ListCreateAPIView):
    permission_classes = ()
    serializer_class = EventRegisterSerializer
    queryset = EventRegister.objects.filter(id__isnull=True)


class EventListView(generics.ListAPIView):
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = EventFilter

    def get_queryset(self):
        raw_query = "select ev.* from mediacontents_event ev " \
                    "join mediacontents_eventprogram evp on ev.abstractseo_ptr_id = evp.event_id  " \
                    "join mediacontents_eventprogramday evpd on evp.id = evpd.event_program_id " \
                    "where ev.is_active='ACTIVE' order by evpd.register_date asc"

        return Event.objects.raw_as_qs(raw_query)

    def get_serializer_class(self):
        if not self.request.GET.get('seo_url'):
            return EventListSerializer

        return EventSerializer


class ThemeListView(generics.ListAPIView):
    serializer_class = ThemeSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    queryset = Theme.objects.all()
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    # filterset_class = ThemeMediaContentFilter
    filterset_fields = ['event', 'webinar']


class EventWebinarListView(generics.ListAPIView):
    serializer_class = EventWebinarSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    queryset = EventWebinar.objects.all()


class WebinarListView(generics.ListAPIView):
    serializer_class = WebinarSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    queryset = Webinar.objects.filter(is_active=ACTIVE).order_by('-id')
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = WebinarFilter


class MediaContentListView(generics.ListAPIView):
    serializer_class = MediaContentListSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    queryset = MediaContent.objects.all()
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = MediaContentFilter

    def get_serializer_class(self):
        if not self.request.GET.get('seo_url'):
            return MediaContentListSerializer

        return MediaContentSerializer


class NewListView(generics.ListAPIView):
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    queryset = New.objects.filter(is_active=ACTIVE).order_by('-my_order', '-id')
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = NewFilter

    def get_queryset(self):
        default_order = '-my_order'

        request = self.request
        avoid_seo_url = request.GET.get('avoid_seo_url')
        qfilter = Q(id__isnull=False)

        if avoid_seo_url:
            qfilter.add(~Q(seo_url=avoid_seo_url, ), qfilter.connector)

        if request.GET.get('order_by'):
            if request.GET.get('order_by') == 'created_at':
                default_order = 'register_date'
            else:
                default_order = '-register_date'

        if request.GET.get('first'):
            return New.objects.filter(qfilter, my_order__isnull=False, is_active=ACTIVE).order_by('my_order', '-id')

        if request.GET.get('seo_url'):
            return New.objects.filter(qfilter, is_active=ACTIVE).order_by(default_order, '-id')

        return New.objects.filter(qfilter, my_order__isnull=True, is_active=ACTIVE).order_by(default_order, '-id')

    def get_serializer_class(self):
        if self.request.GET.get('seo_url'):
            return NewSerializer

        return NewListSerializer
