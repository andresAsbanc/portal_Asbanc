from app.commons.fields import RichTextUploadingYoutubeField
from upload_validator import FileTypeValidator
from .constants import (TYPE_VIDEO_CHOICES, URL, RELEVANT_CHOICES, IS_ACTIVE_CHOICES, ACTIVE, TYPE_TIPS_CHOICES,
                        TEMPLATE_BANKED_CHOICES, TEMPLATE_3, TYPE_IMAGE_VIDEO_CHOICES)
from django.db import models
from datetime import datetime
from model_utils.managers import InheritanceManager
from app.commons.validators import ImageDimensionsValidator
from django.utils.text import slugify


class AbstractSEO(models.Model):
    seo_url = models.SlugField(
        verbose_name=u'SEO Url',
        max_length=200
    )

    seo_title = models.TextField(
        verbose_name=u'SEO Título',
        max_length=60
    )

    seo_description = models.TextField(
        verbose_name=u'SEO Descripción',
        max_length=160
    )

    seo_keyword = models.TextField(
        verbose_name=u'SEO KeyWords',
        max_length=200
    )

    seo_image = models.FileField(
        verbose_name=u'SEO Imagen',
        upload_to='home/image',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png']),
            ImageDimensionsValidator(width=1240, height=630)
        ],
        help_text='El ancho debe ser 1240px y la altura 630px, los formatos permitidos son JPG Y PNG'
    )

    objects = InheritanceManager()

    def save(self, *args, **kwargs):
        self.seo_url = slugify(self.seo_url.lower())
        super(AbstractSEO, self).save(*args, **kwargs)

    def __str__(self):
        return f'{self.seo_url}'

    class Meta:
        verbose_name = u'SEO'
        verbose_name_plural = u'SEO'


class AbstractContentMedia(models.Model):
    text = models.TextField(
        verbose_name=u'ToolTip'
    )

    image = models.FileField(
        verbose_name=u'Imagen',
        upload_to='webinar/main_image',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png']),
        ],
        help_text=u'los formatos permitidos son JPG Y PNG'
    )

    def __str__(self):
        return f'Contenido Carrousel - {self.id}'

    class Meta:
        verbose_name = u'Contenido Carrousel'
        verbose_name_plural = u'Contenido Carrousel'


class AbstractContentTitleText(models.Model):
    text = RichTextUploadingYoutubeField(
        verbose_name=u'Title',
    )

    def __str__(self):
        return f'Contenido Título Texto - {self.id}'

    class Meta:
        verbose_name = u'Segmento Título Texto'
        verbose_name_plural = u'Segmento Título Texto'


class AbstractContentText(models.Model):
    text = RichTextUploadingYoutubeField(
        verbose_name=u'Texto',
        blank=True,
        null=True,
    )

    def __str__(self):
        return f'Contenido Texto - {self.id}'

    class Meta:
        verbose_name = u'Segmento Texto'
        verbose_name_plural = u'Segmento Texto'


class AbstractContentGallery(models.Model):
    type = models.CharField(
        verbose_name=u'Tipo',
        max_length=20,
        choices=TYPE_IMAGE_VIDEO_CHOICES,
        default=URL
    )

    url = models.URLField(
        verbose_name=u'Link',
        null=True,
        blank=True
    )

    image_desktop = models.FileField(
        verbose_name=u'Imagen',
        upload_to='content/gallery/image_desktop',
        validators=[FileTypeValidator(
            allowed_types=['image/jpeg', 'image/png']),
            ImageDimensionsValidator(width=1240, height=630)],
        help_text='El ancho debe ser 1240px y la altura 630px, los formatos permitidos son JPG Y PNG',
        null=True,
        blank=True
    )

    # image_mobile = models.FileField(
    #     verbose_name=u'Imagen Mobile',
    #     upload_to='content/gallery/image_mobile',
    #     validators=[FileTypeValidator(
    #         allowed_types=['image/jpeg', 'image/png']
    #     )],
    #     null=True,
    #     blank=True
    # )

    def __str__(self):
        return f'Contenido Galería - {self.id}'

    class Meta:
        verbose_name = u'Segmento Galería'
        verbose_name_plural = u'Segmento Galería'


class AbstractContentImage(models.Model):
    image_desktop = models.FileField(
        verbose_name=u'Imagen',
        upload_to='content/image/image_desktop',
        validators=[FileTypeValidator(
            allowed_types=['image/jpeg', 'image/png']
        ),
            ImageDimensionsValidator(width=1240, height=630)],
        help_text='El ancho debe ser 1240px y la altura 630px, los formatos permitidos son JPG Y PNG',
    )

    # image_mobile = models.FileField(
    #     verbose_name=u'Imagen Mobile',
    #     upload_to='content/image/image_mobile',
    #     validators=[FileTypeValidator(
    #         allowed_types=['image/jpeg', 'image/png']
    #     )]
    # )

    def __str__(self):
        return f'Contenido Imagen - {self.id}'

    class Meta:
        verbose_name = u'Segmento Solo Imagen'
        verbose_name_plural = u'Segmento Solo Imagen'


class AbstractContentVideo(models.Model):
    type = models.CharField(
        verbose_name=u'Tipo',
        max_length=20,
        choices=TYPE_VIDEO_CHOICES,
        default=URL
    )

    url = models.URLField(
        verbose_name=u'Link'
    )

    file = models.FileField(
        verbose_name=u'Video',
        upload_to='content/video',
        validators=[FileTypeValidator(
            allowed_types=['video/mp4']
        )]
    )

    title = models.TextField(
        verbose_name=u'Título',
    )

    sub_title = models.TextField(
        verbose_name=u'Sub Título',
    )

    origin = models.TextField(
        verbose_name=u'Fuente',
    )

    note = models.TextField(
        verbose_name=u'Nota',
    )

    def __str__(self):
        return f'Contenido Video - {self.id}'

    class Meta:
        verbose_name = u'Segmento Solo Video'
        verbose_name_plural = u'Segmento Solo Video'


class AbstractContentTextImage(models.Model):
    text = RichTextUploadingYoutubeField(
        verbose_name=u'Columna 1 - Texto',
        blank=True,
        null=True,
    )

    type = models.CharField(
        verbose_name=u'Tipo',
        max_length=20,
        choices=TYPE_IMAGE_VIDEO_CHOICES,
        default=URL
    )

    url = models.URLField(
        verbose_name=u'Columna 2 - URL Video ',
        null=True,
        blank=True
    )

    image_desktop = models.FileField(
        verbose_name=u'Columna 2 - Imagen',
        upload_to='content/image/image_desktop',
        validators=[FileTypeValidator(
            allowed_types=['image/jpeg', 'image/png']
        ),
            ImageDimensionsValidator(width=1240, height=630)],
        help_text='El ancho debe ser 1240px y la altura 630px, los formatos permitidos son JPG Y PNG',
        null=True,
        blank=True
    )

    # image_mobile = models.FileField(
    #     verbose_name=u'Columna 2 - Imagen Mobile',
    #     upload_to='content/image/image_mobile',
    #     validators=[FileTypeValidator(
    #         allowed_types=['image/jpeg', 'image/png']
    #     )],
    #     null=True,
    #     blank=True
    # )

    def __str__(self):
        return f'Contenido Texto e Imagen - {self.id}'

    class Meta:
        verbose_name = u'Segmento Tipo 2 Columnas Texto e Imagen'
        verbose_name_plural = u'Segmento Tipo 2 Columnas Texto e Imagen'


class AbstractContentTextVideo(models.Model):
    text = RichTextUploadingYoutubeField(
        verbose_name=u'Columna 1 - Texto',
        blank=True,
        null=True,
    )

    type = models.CharField(
        verbose_name=u'Columna 2 - Tipo',
        max_length=20,
        choices=TYPE_VIDEO_CHOICES,
        default=URL
    )

    url = models.URLField(
        verbose_name=u'Columna 2 - Link',
        null=True,
        blank=True
    )

    file = models.FileField(
        verbose_name=u'Columna 2 - Archivo',
        upload_to='content/video',
        validators=[FileTypeValidator(
            allowed_types=['video/mp4']
        )],
        null=True,
        blank=True
    )

    title = models.TextField(
        verbose_name=u'Columna 2 - Título',
    )

    sub_title = models.TextField(
        verbose_name=u'Columna 2 - Sub Título',
    )

    origin = models.TextField(
        verbose_name=u'Columna 2 - Fuente',
    )

    note = models.TextField(
        verbose_name=u'Columna 2 - Nota',
    )

    def __str__(self):
        return f'Contenido Texto y Video - {self.id}'

    class Meta:
        verbose_name = u'Segmento Tipo 2 Columnas Texto y Video'
        verbose_name_plural = u'Segmento Tipo 2 Columnas Texto y Video'


class AbstractContentImageText(models.Model):
    type = models.CharField(
        verbose_name=u'Tipo',
        max_length=20,
        choices=TYPE_IMAGE_VIDEO_CHOICES,
        default=URL
    )

    url = models.URLField(
        verbose_name=u'Columna 2 - URL Video ',
        null=True,
        blank=True
    )

    image_desktop = models.FileField(
        verbose_name=u'Columna 1 - Imagen',
        upload_to='content/image/image_desktop',
        validators=[FileTypeValidator(
            allowed_types=['image/jpeg', 'image/png']
        ),
            ImageDimensionsValidator(width=1240, height=630)],
        help_text='El ancho debe ser 1240px y la altura 630px, los formatos permitidos son JPG Y PNG',
        null=True,
        blank=True
    )

    # image_mobile = models.FileField(
    #     verbose_name=u'Columna 1 - Imagen Mobile',
    #     upload_to='content/image/image_mobile',
    #     validators=[FileTypeValidator(
    #         allowed_types=['image/jpeg', 'image/png']
    #     )],
    #     null=True,
    #     blank=True
    # )

    text = RichTextUploadingYoutubeField(
        verbose_name=u'Columna 2 - Texto',
        blank=True,
        null=True,
    )

    def __str__(self):
        return f'Contenido Imagen y Texto - {self.id}'

    class Meta:
        verbose_name = u'Segmento Tipo 2 Columnas Imagen y Texto'
        verbose_name_plural = u'Segmento Tipo 2 Columnas Imagen y Texto'


class AbstractContentVideoText(models.Model):
    type = models.CharField(
        verbose_name=u'Columna 1 - Tipo',
        max_length=20,
        choices=TYPE_VIDEO_CHOICES,
        default=URL
    )

    url = models.URLField(
        verbose_name=u'Columna 1 - Link',
        null=True,
        blank=True
    )

    file = models.FileField(
        verbose_name=u'Columna 1 - Archivo',
        upload_to='content/video',
        validators=[FileTypeValidator(
            allowed_types=['video/mp4']
        )],
        null=True,
        blank=True
    )

    title = models.TextField(
        verbose_name=u'Columna 1 - Título',
    )

    sub_title = models.TextField(
        verbose_name=u'Columna 1 - Sub Título',
    )

    origin = models.TextField(
        verbose_name=u'Columna 1 - Fuente',
    )

    note = models.TextField(
        verbose_name=u'Columna 1 - Nota',
    )

    text = RichTextUploadingYoutubeField(
        verbose_name=u'Columna 2 - Texto',
        blank=True,
        null=True,
    )

    def __str__(self):
        return f'Contenido Video y Texto - {self.id}'

    class Meta:
        verbose_name = u'Segmento Tipo 2 Columnas Video y Texto'
        verbose_name_plural = u'Segmento Tipo 2 Columnas Video y Texto'


class AbstractTheme(models.Model):
    title = models.TextField(
        verbose_name=u'Tema',
    )

    is_active = models.CharField(
        verbose_name=u'Estado',
        max_length=20,
        choices=IS_ACTIVE_CHOICES,
        default=ACTIVE
    )

    def __str__(self):
        return f'{self.title}'

    class Meta:
        verbose_name = u'Tema'
        verbose_name_plural = u'Tema'


class AbstractSubTheme(models.Model):
    title = models.TextField(
        verbose_name=u'Tema',
    )

    is_active = models.CharField(
        verbose_name=u'Estado',
        max_length=20,
        choices=IS_ACTIVE_CHOICES,
        default=ACTIVE
    )

    def __str__(self):
        return f'{self.title}'

    class Meta:
        verbose_name = u'Sub-Tema'
        verbose_name_plural = u'Sub-Tema'


class AbstractTips(AbstractSEO):
    title = models.TextField(
        verbose_name=u'Título',
    )
    relevant = models.CharField(
        verbose_name=u'Relevante',
        max_length=20,
        choices=RELEVANT_CHOICES,
        null=True,
        blank=True
    )

    register_date = models.DateTimeField(
        verbose_name=u'Fecha de Registro',
        default=datetime.now
    )

    theme = models.ForeignKey(
        AbstractTheme,
        verbose_name=u'Tema',
        on_delete=models.PROTECT
    )

    sub_theme = models.ForeignKey(
        AbstractSubTheme,
        verbose_name=u'Sub Tema',
        on_delete=models.PROTECT,
        null=True,
        blank=True
    )

    type = models.CharField(
        verbose_name=u'Tipo Recurso',
        max_length=20,
        choices=TYPE_TIPS_CHOICES,
        default=URL
    )

    url = models.URLField(
        verbose_name=u'Link YouTube',
        blank=True,
        null=True
    )

    file = models.FileField(
        verbose_name=u'Imagen/Video',
        upload_to='tips/file',
        blank=True,
        null=True,
        help_text='*Los formatos permitidos son JPG Y PNG (Imagenes) y MP4 (Videos). La imagen debe ser 1240px de ancho y la altura 630px,'
    )

    text = models.TextField(
        verbose_name=u'Descripción Corta',
        max_length=400
    )

    is_active = models.CharField(
        verbose_name=u'Estado',
        max_length=20,
        choices=IS_ACTIVE_CHOICES,
        default=ACTIVE
    )

    template = models.CharField(
        verbose_name=u'Plantilla',
        max_length=1,
        default=TEMPLATE_3,
        choices=TEMPLATE_BANKED_CHOICES
    )

    related_content = models.BooleanField(
        verbose_name=u'Contenido Relacionado',
        default=False
    )

    def __str__(self):
        return f'{self.title}'

    class Meta:
        verbose_name = u'Consejos'
        verbose_name_plural = u'Consejos'
