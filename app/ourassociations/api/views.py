from rest_framework import generics
from app.ourassociations.models import (OurAssociations, Regulations, UnionActivities)
from .serializers import OurAssociationsSerializer, RegulationsSerializer, UnionActivitiesSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly


class AboutListViews(generics.ListAPIView):
    serializer_class = OurAssociationsSerializer
    queryset = OurAssociations.objects.all()
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']


class RegulationsListViews(generics.ListAPIView):
    serializer_class = RegulationsSerializer
    queryset = Regulations.objects.all()
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']


class UnionActivitiesViews(generics.ListAPIView):
    serializer_class = UnionActivitiesSerializer
    queryset = UnionActivities.objects.all()
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
