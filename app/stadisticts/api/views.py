from rest_framework import generics
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend

from app.stadisticts.models import Rates, TrimesterReports, ListReports, BankingReports, ListBankingReports
from .serializers import (RatesSerializers, TrimesterReportsSerializers, ListReportsSerializers,
                          BankingReportsSerializers, ListBankingReportsSerializers)
from app.commons.filter_api import (RatesFilter, TrimesterReportsFilter, ListReportsFilter, BankingReportsFilter,
                                    ListBankingReportsFilter)
from app.commons.constants import ACTIVE
from rest_framework.permissions import IsAuthenticatedOrReadOnly


class RatesListView(generics.ListAPIView):
    serializer_class = RatesSerializers
    queryset = Rates.objects.all()
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    filterset_class = RatesFilter


class TrimesterReportsListView(generics.ListAPIView):
    serializer_class = TrimesterReportsSerializers
    queryset = TrimesterReports.objects.all()
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    filterset_class = TrimesterReportsFilter


class ListReportsListView(generics.ListAPIView):
    serializer_class = ListReportsSerializers
    queryset = ListReports.objects.order_by('year')
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = ListReportsFilter


class BankingReportsListView(generics.ListAPIView):
    serializer_class = BankingReportsSerializers
    queryset = BankingReports.objects.all()
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    filterset_class = BankingReportsFilter


class ListBankingReportsListView(generics.ListAPIView):
    serializer_class = ListBankingReportsSerializers
    queryset = ListBankingReports.objects.filter(is_active=ACTIVE).order_by('-register_date')
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = ListBankingReportsFilter
