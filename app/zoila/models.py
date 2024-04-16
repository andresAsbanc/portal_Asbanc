from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth import get_user_model
from django.db.models.signals import pre_save
from django.utils.text import slugify
from django.shortcuts import reverse
from upload_validator import FileTypeValidator
from app.commons.fields import RichTextUploadingYoutubeField
from app.commons.validators import ImageDimensionsValidator
# Create your models here.

User = get_user_model()


class Article(models.Model):
    slug = models.SlugField(verbose_name=u'Slug',max_length=200)
    title = models.CharField(max_length=100, verbose_name=u'Título')
    image = models.FileField( 
        verbose_name=u'Imagen',
        upload_to='articlesZoila/image',
        validators=[FileTypeValidator(
            allowed_types=['image/jpeg', 'image/png']
        ), ImageDimensionsValidator(width=633, height=255)],
        help_text=u'El ancho debe ser 633px y la altura 255px, los formatos permitidos son JPG Y PNG'
    )
    summary = RichTextUploadingYoutubeField(
        verbose_name=u'Resumen'
    )
    # = models.TextField(verbose_name=u'Resumen')
    link = models.URLField(max_length=200, verbose_name='Enlace', blank=True, null=True)
    is_active = models.BooleanField(
        verbose_name=u'Estado',
        default=True
    )
    created_at = models.DateTimeField(auto_now=False, auto_now_add=True, verbose_name='Fecha de Creación')
    updated_at = models.DateTimeField(auto_now=True, auto_now_add=False, verbose_name='Fecha de Actualización')
    
    def save(self, *args, **kwargs):
        # calling super so that the instance will get created and self.id will be accessible.
        super(Article, self).save(*args, **kwargs)
        if not self.slug:
            slug = slugify(self.title.lower())
            try:
                _obj = Article.objects.get(slug=slug)
                slug += "-" + str(self.id)
            except Article.DoesNotExist:
                pass
            self.slug = slug
            self.save()
            
    def __str__(self):
        return self.title

    class Meta:
        verbose_name = u'Artículo'
        verbose_name_plural = u'Artículos'
        ordering = ["-created_at", "-updated_at"]

     