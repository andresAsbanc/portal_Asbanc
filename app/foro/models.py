from django.contrib.auth import get_user_model
from django.db import models
from django.shortcuts import reverse
from django.utils.text import slugify
from upload_validator import FileTypeValidator
from app.commons.validators import ImageDimensionsValidator

User = get_user_model()


class PostCategory(models.Model):
    title = models.CharField(max_length=100, verbose_name=u'Titulo', null=True)
    is_active = models.BooleanField(
        verbose_name=u'Estado',
        default=True
    )
    created_at = models.DateTimeField(auto_now=False, auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True, auto_now_add=False)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["-created_at", "-updated_at"]


class Post(models.Model):
    slug = models.SlugField(verbose_name=u'Slug',max_length=200)
    title = models.CharField(max_length=100, verbose_name=u'Título')
    body = models.TextField(verbose_name=u'Contenido')
    category = models.ForeignKey(PostCategory, on_delete=models.CASCADE, default=1, verbose_name='Categoria', null=True)
    #author = models.ForeignKey(User, on_delete=models.CASCADE, default=1, verbose_name='Usuario')
    author = models.CharField(max_length=50, verbose_name=u'Autor')
    # description = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now=False, auto_now_add=True, verbose_name='Fecha de Creación')
    updated_at = models.DateTimeField(auto_now=True, auto_now_add=False, verbose_name='Fecha de Actualización')
    image = models.ImageField(upload_to='media', blank=True, null=True)
    url = models.URLField(max_length=500,verbose_name='Enlace', blank=True, null=True)
    likes = models.IntegerField(verbose_name='Likes', default=0)
    is_active = models.BooleanField(
        verbose_name=u'Estado',
        default=True
    )
    #def save(self, *args, **kwargs):
    #    self.slug = slugify(self.title.lower())
    #    super(Post, self).save(*args, **kwargs)

    def save(self, *args, **kwargs):
        # calling super so that the instance will get created and self.id will be accessible.
        super(Post, self).save(*args, **kwargs)
        if not self.slug:
            slug = slugify(self.title.lower())
            try:
                post_obj = Post.objects.get(slug=slug)
                slug += "-" + str(self.id)
            except Post.DoesNotExist:
                pass
            self.slug = slug
            self.save()

    def __str__(self):
        return self.title

    @property
    def category_title(self):
        return self.category.title

    class Meta:
        verbose_name = u'Tema'
        verbose_name_plural = u'Temas'
        ordering = ["-created_at", "-updated_at"]

    def get_api_url(self):
        try:
            return reverse("posts_api:post_detail", kwargs={"slug": self.slug})
        except:
            None

    @property
    def comments(self):
        instance = self
        qs = Comment.objects.filter(parent=instance)
        return qs


def replace_blanks_with_dashes(value):
    return value.replace(' ', '-')


class Comment(models.Model):
    parent = models.ForeignKey(Post, on_delete=models.CASCADE)
    author = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True)
    name = models.CharField(max_length=100, verbose_name=u'Nombre', null=True)
    body = models.TextField(verbose_name=u'Comentario')
    is_active = models.BooleanField(
        verbose_name=u'Estado',
        default=False
    )
    created_at = models.DateTimeField(auto_now=False, auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True, auto_now_add=False)

    likes = models.IntegerField(verbose_name='Likes', default=0)
    parent_response = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE)

    class Meta:
        ordering = ["-created_at", "-updated_at"]


class PostLink(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    link = models.URLField(max_length=500, verbose_name='Enlace', blank=False, null=False)
    created_at = models.DateTimeField(auto_now=False, auto_now_add=True)

    def __str__(self):
        return self.link

    class Meta:
        ordering = ["-created_at"]



class PostFiles(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    file = models.FileField( 
        verbose_name=u'Archivo',
        upload_to='post/files',
        validators=[FileTypeValidator(
            allowed_types=['image/jpeg', 'image/png', 'application/pdf', 'application/msword','application/vnd.ms-excel']
        )]
    )
    type = models.IntegerField(verbose_name='Tipo', default=1)
    created_at = models.DateTimeField(auto_now=False, auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
