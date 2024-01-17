from rest_framework import generics
from app.service.models import Types, Services, Contacts
from .serializers import TypeSerializer, ServicesSerializer, ContactsSerializer

from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from app.commons.filter_api import ServicesFilter
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from rest_framework.response import Response
from rest_framework.views import APIView
import json


class TypeListViews(generics.ListAPIView):
    serializer_class = TypeSerializer
    queryset = Types.objects.all()
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']


class ServicesListViews(generics.ListAPIView):
    serializer_class = ServicesSerializer
    queryset = Services.objects.filter(is_active=True)
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = ServicesFilter


# class ContactsCreateView(generics.CreateAPIView):
#     allowed_methods = ['POST']
#     queryset = Contacts.objects.all()
#     permission_classes = ()
#     serializer_class = ContactsSerializer
    # {
    #     "name": "Kevyn",
    #     "last_name": "Franco",
    #     "mobile": "932588889",
    #     "email": "kevyn8@hotmail.com",
    #     "comment": "Test",
    #     "type": 1,
    #     "service": 1,
    #     "updated_user": "-",
    #     "asbanc_comment": "-"
    # }

class ContactsCreateView(APIView):
        permission_classes = ()
        allowed_methods = ['POST']

        def get_queryset(self):
            return Contacts.objects.all()

        def post(self, request):

            data = json.loads(request.body)
            serialize = ContactsSerializer(data=data)

            if serialize.is_valid():
                serialize.save()
            else:
                return Response({'status_code': 500})

            return Response({'status_code': 200})
