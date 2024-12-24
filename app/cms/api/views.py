from rest_framework import generics
from app.cms.models import (Home, Contact, OtherPages, Glossary, Faq, FaqGroup, PrivatePolicy, TermConditions,
                            RateSimulations, HeaderFooter, GlossaryStartWith)
from app.cms.api.serializers import (HomeSerializer, ContactSerializer, OtherPagesSerializer, GlossarySerializer,
                                     FaqSerializer, PrivatePolicySerializer, TermConditionsSerializer,
                                     RateSimulationsSerializer, HeaderFooterSerializer, GlossaryStartWithSerializer,
                                     SocialMediaIconsSerializer)
from rest_framework.views import APIView
from rest_framework.response import Response
from app.commons.filter_api import GlossaryFilter

from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from rest_framework.permissions import IsAuthenticatedOrReadOnly

import json


class HeaderFooterView(generics.ListAPIView):
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    serializer_class = HeaderFooterSerializer
    queryset = HeaderFooter.objects.all()


class RateSimulationsView(generics.ListAPIView):
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    serializer_class = RateSimulationsSerializer
    queryset = RateSimulations.objects.all()


class TermConditionsView(generics.ListAPIView):
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    serializer_class = TermConditionsSerializer
    queryset = TermConditions.objects.all()


class PrivatePolicyView(generics.ListAPIView):
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    serializer_class = PrivatePolicySerializer
    queryset = PrivatePolicy.objects.all()


class FaqView(generics.ListAPIView):
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    serializer_class = FaqSerializer
    queryset = Faq.objects.all()


class GlossaryStartWithView(generics.ListAPIView):
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    serializer_class = GlossaryStartWithSerializer
    queryset = GlossaryStartWith.objects.all().order_by('char')


class GlossaryView(generics.ListAPIView):
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    serializer_class = GlossarySerializer
    queryset = Glossary.objects.all()
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = GlossaryFilter

    def get_queryset(self):
        start_with = self.request.GET.get('start_with')
        term = self.request.GET.get('term')
        qfilter = Q(id__isnull=False)
        if start_with:
            qfilter.add(Q(term__startswith=start_with, ), qfilter.connector)

        a, b = 'áéíóúüñÁÉÍÓÚÜÑ', 'aeiouunAEIOUUN'
        trans = str.maketrans(a, b)

        if term:
            glossary_search = Glossary.objects.filter(qfilter)
            glossary_search_id = [gs.id for gs in glossary_search if
                                  gs.term.lower().translate(trans).__contains__(term.lower().translate(trans))]
            qfilter.add(Q(id__in=glossary_search_id, ), qfilter.connector)

        return Glossary.objects.filter(qfilter)


class OtherPageView(generics.ListAPIView):
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    serializer_class = OtherPagesSerializer
    queryset = OtherPages.objects.all()


class HomeView(generics.ListAPIView):
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    serializer_class = HomeSerializer
    queryset = Home.objects.all()


class ContactView(APIView):
    permission_classes = ()

    def get_queryset(self):
        return Contact.objects.all()

    def post(self, request):

        array_to_create = json.loads(request.body)
        for element in array_to_create.get('array_to_create'):
            data = {
                'register_date': element.get('register_date'),
                'origin': element.get('origin'),
                'origin_id': element.get('origin_id'),
                'title': element.get('title'),
                'motive': element.get('motive'),
                'comment': element.get('comment'),
                'state': element.get('state'),
                'name': element.get('name'),
                'mobile': element.get('mobile'),
                'email': element.get('email'),
            }

            serialize = ContactSerializer(data=data)

            if serialize.is_valid():
                serialize.save()
            else:
                return Response({'status_code': 500})

        return Response({'status_code': 200})


class SocialMediaIconsView(generics.ListAPIView):
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    serializer_class = SocialMediaIconsSerializer
    queryset = Home.objects.all()

