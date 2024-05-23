# Create your views here.
from django import views
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.db.models import Q
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.pagination import LimitOffsetPagination
from rest_framework.permissions import IsAuthenticatedOrReadOnly, AllowAny
from rest_framework.response import Response
from rest_framework.generics import ListAPIView, RetrieveUpdateDestroyAPIView
from rest_framework import status
from rest_framework import generics
from rest_framework.views import APIView
from rest_framework import filters
from app.foro.api.serializers import PostCategorySerializer, PostCreateUpdateSerializer, PostFileCreateSerializer, PostLinkCreateSerializer, PostListSerializer, PostDetailSerializer, \
    CommentCreateUpdateSerializer, CommentSerializer, PostsSummarySerializer, YourSerializer
from app.foro.mixins import MultipleFieldLookupMixin
from app.foro.models import Post, Comment, PostCategory, PostFiles
from app.foro.pagination import PostLimitOffsetPagination
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser, FileUploadParser
from rest_framework.views import APIView
import json


class CreatePostFileAPIView(APIView):
    permission_classes = []
    parser_classes = (MultiPartParser,)
    #allowed_methods = ['POST']

    def post(self, request, format=None):
        strPost = request.data['post']
        post = json.loads(strPost)
        
        strLinks = request.data['links']
        if strLinks != '':
            links = json.loads(strLinks)
                
        serializer = PostCreateUpdateSerializer(data=post)
        if serializer.is_valid(raise_exception=True):

            serializer.save()

            post = serializer.instance

            #Guardar links
            for link in links:
                serializerLink = PostLinkCreateSerializer(data=link)
                if serializerLink.is_valid(raise_exception=True):
                    serializerLink.save(post=post)


            #Guardar files e imagenes
            for filename, file in request.FILES.items(): 
                if "file" in filename:
                    PostFiles.objects.create(post=post, file=file, type= 1)
                if "image" in filename:
                    PostFiles.objects.create(post=post, file=file, type= 2)

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        else:
            return Response(data={"errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
         

class CreatePostAPIView(ListAPIView):
    """
    post:
        Creates a new post instance. Returns created post data

        parameters: [title, body, description, image]
    """

    # queryset = Post.objects.all()
    # serializer_class = PostCreateUpdateSerializer
    # permission_classes = (AllowAny,)
    #permission_classes = []
    #allowed_methods = ['POST']
    parser_classes = [FileUploadParser]

    def post(self, request, *args, **kwargs):
        file_obj = request.data['file']
        serializer = PostCreateUpdateSerializer(data=request.data['post'])
        if serializer.is_valid(raise_exception=True):
            # serializer.save(author=request.user)
            serializer.save()

            post = serializer.instance

            #Guardar links
            links=request.data['links']

            for link in links:
                serializerLink = PostLinkCreateSerializer(data=link)
                if serializerLink.is_valid(raise_exception=True):
                    serializerLink.save(post=post)


            #Guardar files
            files=request.data['files']

            for file in files:
                serializerFile = PostFileCreateSerializer(data=file)
                if serializerFile.is_valid(raise_exception=True):
                    serializerFile.save(post=post)

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(data={"errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)


class AddLikeToPostAPIView(ListAPIView):
    """
    post:
        Updates number of likes. Returns created post data

        parameters: [title, body, description, image]
    """

    # queryset = Post.objects.all()
    # serializer_class = PostCreateUpdateSerializer
    # permission_classes = (AllowAny,)
    permission_classes = []
    allowed_methods = ['PATCH']

    def patch(self, request, id_):
        post = Post.objects.get(id=id_)
        # set partial=True to update a data partially
        updated_likes = {'likes': post.likes + 1}
        serializer = PostListSerializer(post, data=updated_likes, partial=True)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(data=serializer.data, status=status.HTTP_200_OK)
        return Response(data={"errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)


class AddLikeToCommentAPIView(ListAPIView):
    """
    post:
        Updates number of likes. Returns created post data

        parameters: [title, body, description, image]
    """

    # queryset = Post.objects.all()
    # serializer_class = PostCreateUpdateSerializer
    # permission_classes = (AllowAny,)
    permission_classes = []
    allowed_methods = ['PATCH']

    def patch(self, request, id_):
        comment = Comment.objects.get(id=id_)
        # set partial=True to update a data partially
        updated_likes = {'likes': comment.likes + 1}
        serializer = CommentSerializer(comment, data=updated_likes, partial=True)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(data=serializer.data, status=status.HTTP_200_OK)
        return Response(data={"errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

class ListPostAPIView(ListAPIView):
    """
    get:
        Returns a list of all existing posts
    """

    queryset = Post.objects.all().filter(is_active=True)
    serializer_class = PostListSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    pagination_class = PostLimitOffsetPagination

    # def get(self, request, *args, **kwargs):
    #     return self.list(request, *args, **kwargs)

class ListPostFiltersAPIView(generics.ListAPIView):
    serializer_class = PostListSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    queryset = Post.objects.all().filter(is_active=True)
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    pagination_class = PostLimitOffsetPagination

    def get_queryset(self):
        category_id = self.request.GET.get('category_id')
        term = self.request.GET.get('term')
        qfilter = Q(id__isnull=False)
        
        a, b = 'áéíóúüñÁÉÍÓÚÜÑ', 'aeiouunAEIOUUN'
        trans = str.maketrans(a, b)

        if term:

            search = Post.objects.filter(qfilter)
            search_id = [gs.id for gs in search if
                                  gs.title.lower().translate(trans).__contains__(term.lower().translate(trans))]
 
            qfilter.add(Q(id__in=search_id, ), qfilter.connector)

        qs = Post.objects.filter(is_active=True).filter(qfilter)

        if category_id:
            qs = qs.filter(category__id=category_id)
         

        return qs
    
class DetailPostAPIView(RetrieveUpdateDestroyAPIView):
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

    queryset = Post.objects.all()
    lookup_field = "slug"
    serializer_class = PostDetailSerializer
    # permission_classes = [IsAuthenticatedOrReadOnly]
    permission_classes = []


# ================== Comments =========================
class ListAllCommentAPIView(ListAPIView):
    """
    get:
        Returns a list of all existing posts
    """

    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = []
    pagination_class = LimitOffsetPagination


class ListCommentAPIView(APIView):
    """
    get:
        Returns the list of comments on a particular post
    """

    permission_classes = []

    def get(self, request, id_):
        post = Post.objects.get(id=id_)
        comments = Comment.objects.filter(parent=post).filter(is_active=True)
        serializer = CommentSerializer(comments, many=True)
        return Response(serializer.data, status=200)


class ListCommentBySlugAPIView(APIView):
    """
    get:
        Returns the list of comments on a particular post
    """

    permission_classes = []

    def get(self, request, slug):
        post = Post.objects.get(slug=slug)
        comments = Comment.objects.filter(parent=post).filter(is_active=True)
        serializer = CommentSerializer(comments, many=True)
        return Response(serializer.data, status=200)




class CreateCommentAPIView(APIView):
    """
    post:
        Create a comment instnace. Returns created comment data

        parameters: [slug, body]

    """

    serializer_class = CommentCreateUpdateSerializer
    permission_classes = []

    def post(self, request, id_, *args, **kwargs):
        post = get_object_or_404(Post, id=id_)
        parent_response_id =request.data.get('parent_response')
        comment_parent = None

        if parent_response_id != None:
            comment_parent = Comment.objects.get(id=request.data.get('parent_response'))
        

        serializer = CommentCreateUpdateSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save(author=request.user if request.user.is_authenticated else None
                            , parent=post, parent_response=comment_parent)
            return Response(serializer.data, status=200)
        else:
            return Response({"errors": serializer.errors}, status=400)


class CreateCommentBySlugAPIView(APIView):
    """
    post:
        Create a comment instnace. Returns created comment data

        parameters: [slug, body]

    """

    serializer_class = CommentCreateUpdateSerializer
    permission_classes = []

    def post(self, request, slug, *args, **kwargs):
        post = get_object_or_404(Post, slug=slug)
        serializer = CommentCreateUpdateSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save(author=request.user if request.user.is_authenticated else None, parent=post)
            return Response(serializer.data, status=200)
        else:
            return Response({"errors": serializer.errors}, status=400)



class DetailCommentAPIView(MultipleFieldLookupMixin, RetrieveUpdateDestroyAPIView):
    """
    get:
        Returns the details of a comment instance. Searches comment using comment id and post slug in the url.

    put:
        Updates an existing comment. Returns updated comment data

        parameters: [parent, author, body]

    delete:
        Delete an existing comment

        parameters: [parent, author, body]
    """

    permission_classes = []

    queryset = Comment.objects.all()
    lookup_fields = ["parent", "id"]
    serializer_class = CommentCreateUpdateSerializer




# ================== Post Categories ======================

class ListAllPostCategoriesAPIView(generics.ListAPIView):
    """
    get:
        Returns a list of all existing post categories
    """
    permission_classes = (IsAuthenticatedOrReadOnly,)
    allowed_methods = ['GET']
    queryset = PostCategory.objects.filter(is_active=True).all()
    serializer_class = PostCategorySerializer


class ListPostsInfoAPIView(APIView):
    permission_classes = (IsAuthenticatedOrReadOnly,)

    def get(self, request):
        results = PostsSummarySerializer('').data
     
        return Response(results)