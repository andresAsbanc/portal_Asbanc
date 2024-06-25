import os
from django.conf import settings
from django.contrib.auth import get_user_model
from rest_framework import serializers

from app.foro.models import Post, Comment, PostCategory, PostFiles, PostLink

User = get_user_model()


class PostCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = [
            "title",
            "category",
            "author",
            "body"
        ]

    def validate_title(self, value):
        if len(value) > 100:
            return serializers.ValidationError("Max title length is 100 characters")
        return value

    # def validate_description(self, value):
    #     if len(value) > 200:
    #         return serializers.ValidationError(
    #             "Max description length is 200 characters"
    #         )
    #     return value

    def clean_image(self, value):
        initial_path = value.path
        new_path = settings.MEDIA_ROOT + value.name
        os.rename(initial_path, new_path)
        return value

class PostLinkCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostLink
        fields = [
            "link"
        ]

    def validate_link(self, value):
        if len(value) > 200:
            return serializers.ValidationError("Max title length is 200 characters")
        return value


class PostFileCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostFiles
        fields = [
            "file",
            "type"
        ]
class PostFileListSerializer(serializers.ModelSerializer):
    filename = serializers.SerializerMethodField(read_only=True)
    class Meta:
        model = PostFiles
        fields = [
            "file",
            "filename",
            "type"
        ]
    def get_filename(self, obj):
        uploadTo = obj.file.field.upload_to + "/"
        return obj.file.name.replace(uploadTo, "")

class PostListSerializer(serializers.ModelSerializer):
    url = serializers.SerializerMethodField()
    comments = serializers.SerializerMethodField(read_only=True)
    files = serializers.SerializerMethodField(read_only=True)
    category_title = serializers.ReadOnlyField()
    bestcomment = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Post
        fields = [
            "id",
            "url",
            "slug",
            "title",
            "category_title",
            "body",
            "author",
            "image",
            # "description",
            "comments",
            "bestcomment",
            "files",
            "likes",
            "created_at"
        ]

    def get_comments(self, obj):
        qs = Comment.objects.filter(parent=obj).filter(is_active=True).filter(parent_response=None).count()
        return qs
    
    def get_bestcomment(self, obj):
     
        qs = Comment.objects.filter(parent=obj).filter(is_active=True).filter(parent_response=None).order_by('-likes', '-updated_at').first()
        try:
            if qs:
                serializer = BestCommentSerializer(qs, many=False)
                return serializer.data
            else:
                
                return None
        except Exception as e:
            print(e)
        
 
    
    def get_files(self, obj):
        qs = PostFiles.objects.filter(post=obj).filter(type=1)
        try:
            serializer = PostFileListSerializer(qs, many=True)
        except Exception as e:
            print(e)
        return serializer.data

    def get_url(self, obj):
        return obj.get_api_url()


class   PostDetailSerializer(serializers.ModelSerializer):
    slug = serializers.SerializerMethodField(read_only=True)
    #author = serializers.PrimaryKeyRelatedField(read_only=True)
    comments = serializers.SerializerMethodField(read_only=True)
    files = serializers.SerializerMethodField(read_only=True)
    links = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Post
        fields = [
            "id",
            "slug",
            "title",
            #"category",
            # "description",
            "body",
            "author",
            "image",
            "created_at",
            "updated_at",
            "comments",
            "files",
            "links"
        ]

    def get_slug(self, obj):
        return obj.slug

    def get_comments(self, obj):
        qs = Comment.objects.filter(parent=obj).filter(is_active=True).filter(parent_response=None).count()
        return qs

    def get_files(self, obj):
        qs = PostFiles.objects.filter(post=obj)
        try:
            serializer = PostFileListSerializer(qs, many=True)
        except Exception as e:
            print(e)
        return serializer.data

    def get_links(self, obj):
        qs = PostLink.objects.filter(post=obj)
        try:
            serializer = PostLinkCreateSerializer(qs, many=True)
        except Exception as e:
            print(e)
        return serializer.data
  

class CommentSerializer(serializers.ModelSerializer):
    child_comments = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Comment
        fields = [
            "id",
            "parent",
            #"author",
            "name",
            "body",
            "likes",
            "updated_at",
            "child_comments"
        ]

    def get_child_comments(self, obj):
        children = Comment.objects.filter(is_active=True).filter(parent_response=obj)
        try:
            serializer = CommentSerializer(children, many=True)
        except Exception as e:
            print(e)
        return serializer.data

class CommentCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = [
            "id",
            "body",
            "name",
            "created_at",
            "updated_at"
        ]

class PostCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = PostCategory
        fields = [
            "id",
            "title"
        ]


class PostsSummarySerializer(serializers.ModelSerializer):
    totalPosts = serializers.SerializerMethodField(read_only=True)
    totalPostsAuthors = serializers.SerializerMethodField(read_only=True)
    

    class Meta:
        model = PostCategory
        fields = [
            "totalPosts",
            "totalPostsAuthors"
        ]
    
    def get_totalPosts(self, obj):
        qs = Post.objects.filter(is_active=True).count()
        return qs
    
    def get_totalPostsAuthors(self, obj):
        qs = Post.objects.filter(is_active=True).values_list('author', flat=True).distinct().count()
 
        return qs


class BestCommentSerializer(serializers.ModelSerializer):
   

    class Meta:
        model = Comment
        fields = [
            "id",
            "name",
            "body",
            "likes",
            "updated_at"
        ]

 