# Create your views here.
from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticatedOrReadOnly, AllowAny
from rest_framework.response import Response
from rest_framework.generics import ListAPIView, RetrieveUpdateDestroyAPIView
  
from app.commons.constants import ACTIVE
from app.zoila.api.serializers import ArticlesListSerializer
from app.zoila.models import Article
from app.zoila.pagination import ArticleLimitOffsetPagination
 
  
class ListZoylaArticlesAPIView(ListAPIView):
    """
    get:
        Returns a list of all existing articles
    """

    queryset = Article.objects.all().filter(is_active=True)
    serializer_class = ArticlesListSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    pagination_class = ArticleLimitOffsetPagination



class DetailZoylaArticleAPIView(RetrieveUpdateDestroyAPIView):
    """
    get:
        Returns the details of a post instance. Searches post using slug field.

    put:
        Updates an existing post. Returns updated post data

        parameters: [slug, title, body, description, image]

    delete:
        Delete an existing post

        parameters = [slug]
    """

    queryset = Article.objects.all()
    lookup_field = "slug"
    serializer_class = ArticlesListSerializer
    # permission_classes = [IsAuthenticatedOrReadOnly]
    permission_classes = []
 