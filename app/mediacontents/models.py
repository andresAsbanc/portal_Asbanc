from django.db import models, connection
from app.commons.models import (AbstractSEO, AbstractContentText,
                                AbstractContentGallery, AbstractContentImage, AbstractContentVideo,
                                AbstractContentTextImage, AbstractContentTextVideo, AbstractContentImageText,
                                AbstractContentVideoText, AbstractContentMedia)
from django.core.validators import MinLengthValidator
from upload_validator import FileTypeValidator
from app.commons.validators import ImageDimensionsValidator
from app.commons.fields import RichTextUploadingYoutubeField
from app.commons.constants import (IS_ACTIVE_CHOICES, ACTIVE, NEW_ORDER_CHOICES, TEMPLATE_NEW_CHOICES, TEMPLATE_3,
                                   CATEGORY_ORDER_CHOICES, GENDER_CHOICES, MALE, STATE_CONTACT, REGISTERED,
                                   TARIFF_CHOICES, ANTICIPATED, COLOR_CHOICES, BLUE)

from colorfield.fields import ColorField
from django.http import HttpResponse
from datetime import datetime, timedelta

import os
import openpyxl
from openpyxl.writer.excel import save_virtual_workbook


class Theme(models.Model):
    name = models.TextField(
        verbose_name='Tema'
    )

    event = models.BooleanField(
        verbose_name=u'Evento',
        default=True
    )

    webinar = models.BooleanField(
        verbose_name=u'Webinars',
        default=True
    )

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = u'Temas'
        verbose_name_plural = u'Temas'


class EventWebinar(AbstractSEO):
    title = models.TextField(
        verbose_name=u'Liston - Título'
    )

    sub_title = models.TextField(
        verbose_name=u'Liston - Sub Título'
    )

    email = models.EmailField(
        verbose_name=u'Liston - Email'
    )

    mobile = models.TextField(
        verbose_name=u'Liston - Celular',
        validators=[MinLengthValidator(9)],
        max_length=15
    )

    class Meta:
        verbose_name = u'Página Eventos y Webinars'
        verbose_name_plural = u'Página Eventos y Webinars'


class Webinar(AbstractSEO):
    title = models.TextField(
        verbose_name=u'Título',
    )

    description = models.TextField(
        verbose_name=u'Descripción Corta'
    )

    theme = models.ForeignKey(
        Theme,
        related_name=u'theme_webinar',
        verbose_name=u'Temas',
        on_delete=models.PROTECT,
    )

    register_date = models.DateField(
        verbose_name=u'Fecha de Registro',
        auto_now_add=True
    )

    main_image = models.FileField(
        verbose_name=u'Imagen - Principal',
        upload_to='webinar/main_image',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png']),
            ImageDimensionsValidator(width=1240, height=630)
        ],
        help_text='El ancho debe ser 1240px y la altura 630px, los formatos permitidos son JPG Y PNG'
    )

    # catalogue_image = models.FileField(
    #     verbose_name=u'Imagen - Catalogo',
    #     upload_to='webinar/main_image',
    #     validators=[
    #         FileTypeValidator(allowed_types=['image/jpeg', 'image/png']),
    #         ImageDimensionsValidator(width=640, height=360)
    #     ],
    #     help_text='El ancho debe ser 640px y la altura 360px, los formatos permitidos son JPG Y PNG'
    # )

    is_active = models.CharField(
        verbose_name=u'Estado',
        max_length=20,
        choices=IS_ACTIVE_CHOICES,
        default=ACTIVE
    )

    updated_date = models.DateField(
        verbose_name=u'Fecha de Actualización',
        auto_now=True
    )

    @property
    def register_date_internal(self, format_date="%d/%m/%Y"):
        return self.webinardetail_set.first().register_date.strftime(
            format_date) if self.webinardetail_set.exists() else None

    @property
    def register_date_internalv2(self, format_date="%Y-%m-%d"):
        return self.webinardetail_set.first().register_date.strftime(
            format_date) if self.webinardetail_set.exists() else None

    def __str__(self):
        return f'{str(self.id).zfill(4)} {self.title}'

    class Meta:
        verbose_name = u'Webinars'
        verbose_name_plural = u'Webinars'


class WebinarBanner(models.Model):
    webinar = models.ForeignKey(
        Webinar,
        verbose_name=u'Webinar',
        on_delete=models.CASCADE,
    )

    image = models.FileField(
        verbose_name=u'Imagen - Catálogo',
        upload_to='webinar/main_image',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png']),
            ImageDimensionsValidator(width=1240, height=452)
        ],
        help_text='El ancho debe ser 1240px y la altura 452px, los formatos permitidos son JPG Y PNG'
    )

    # color = ColorField(
    #     verbose_name=u'Color Degradado',
    #     default='#FF0000'
    # )

    color = models.CharField(
        verbose_name=u'Degradado',
        choices=COLOR_CHOICES,
        default=BLUE,
        max_length=10
    )

    def __str__(self):
        return f'Banner {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Banners'
        verbose_name_plural = u'Banners'


class WebinarDetail(models.Model):
    webinar = models.ForeignKey(
        Webinar,
        verbose_name=u'Webinar',
        on_delete=models.CASCADE,
    )

    register_date = models.DateField(
        verbose_name=u'Fecha',
        default=datetime.now
    )

    schedule = models.TextField(
        verbose_name=u'Horario',
        max_length=40
    )

    platform = models.TextField(
        verbose_name=u'Plataforma',
        max_length=200
    )

    description = RichTextUploadingYoutubeField(
        verbose_name=u'Texto'
    )

    tagging = models.TextField(
        verbose_name=u'Dirigido a'
    )

    lower = RichTextUploadingYoutubeField(
        verbose_name=u'Listón Inferior'
    )

    def __str__(self):
        return f'Detalle {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Detalle'
        verbose_name_plural = u'Detalle'


class WebinarDetailTagging(models.Model):
    webinar = models.ForeignKey(
        Webinar,
        on_delete=models.CASCADE,
        null=True
    )

    name = models.TextField(
        verbose_name='Nombre'
    )

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = 'Grupo'
        verbose_name_plural = 'Grupo'


class WebinarSponsors(models.Model):
    webinar = models.ForeignKey(
        Webinar,
        verbose_name=u'Webinar',
        on_delete=models.CASCADE,
    )

    name = models.TextField(
        verbose_name=u'Nombre'
    )

    description = models.TextField(
        verbose_name=u'Descripción'
    )

    image = models.FileField(
        verbose_name=u'Logo',
        upload_to='webinar/main_image',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png']),
            ImageDimensionsValidator(width=350, height=310)
        ],
        help_text='El ancho debe ser 350px y la altura 310px, los formatos permitidos son JPG Y PNG'
    )

    url = models.URLField(
        verbose_name=u'URL'
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    def __str__(self):
        return f'Patrocinador {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Listado de Patrocinadores'
        verbose_name_plural = u'Listado de Patrocinadores'
        ordering = ['my_order']


class WebinarSpeakers(models.Model):
    webinar = models.ForeignKey(
        Webinar,
        verbose_name=u'Webinar',
        on_delete=models.CASCADE,
    )

    name = models.TextField(
        verbose_name=u'Nombre'
    )

    title = models.TextField(
        verbose_name=u'Título'
    )

    image = models.FileField(
        verbose_name=u'Imagen',
        upload_to='webinar/main_image',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png']),
            ImageDimensionsValidator(width=150, height=150)
        ],
        help_text='El ancho debe ser 150px y la altura 150px, los formatos permitidos son JPG Y PNG'
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    def __str__(self):
        return f'Ponentes {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Listado de Ponentes'
        verbose_name_plural = u'Listado de Ponentes'
        ordering = ['my_order']


class WebinarRegister(models.Model):
    webinar = models.ForeignKey(
        Webinar,
        verbose_name=u'Webinar',
        on_delete=models.CASCADE,
    )

    title_register = models.TextField(
        verbose_name='Título',
    )

    button_register = models.TextField(
        verbose_name='Nombre de Boton',
    )

    button_url = models.URLField(
        verbose_name='URL Boton',
    )

    title_first = models.TextField(
        verbose_name=u'Sección 1 - Título',
        max_length=40
    )

    image_first = models.FileField(
        verbose_name=u'Sección 1 - Imagen (520 x 500)',
        upload_to='webinar/main_image',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png']),
            ImageDimensionsValidator(width=520, height=500)
        ],
        help_text='El ancho debe ser 520px y la altura 500px, los formatos permitidos son JPG Y PNG'
    )

    tagging_first = models.TextField(
        verbose_name=u'Sección 1 - Viñetas'
    )

    title_second = models.TextField(
        verbose_name=u'Sección 2 - Título',
        max_length=40
    )

    image_second = models.FileField(
        verbose_name=u'Sección 2 - Imagen (520 x 500)',
        upload_to='webinar/main_image',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png']),
            ImageDimensionsValidator(width=520, height=500)
        ],
        help_text='El ancho debe ser 520px y la altura 500px, los formatos permitidos son JPG Y PNG'
    )

    tagging_second = models.TextField(
        verbose_name=u'Sección 2 - Viñetas'
    )

    def __str__(self):
        return f'REGISTRATE {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Registrate'
        verbose_name_plural = u'Registrate'


class WebinarRegisterTaggingFirst(models.Model):
    webinar = models.ForeignKey(
        Webinar,
        on_delete=models.CASCADE,
        null=True
    )
    name = models.TextField(
        verbose_name='Nombre'
    )

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = 'Sección 1 - Viñetas'
        verbose_name_plural = 'Sección 1 - Viñetas'


class WebinarRegisterTaggingSecond(models.Model):
    webinar = models.ForeignKey(
        Webinar,
        on_delete=models.CASCADE,
        null=True
    )
    name = models.TextField(
        verbose_name='Nombre'
    )

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = 'Sección 2 - Viñetas'
        verbose_name_plural = 'Sección 2 - Viñetas'


class WebinarFAQ(models.Model):
    webinar = models.ForeignKey(
        Webinar,
        verbose_name=u'Webinar',
        on_delete=models.CASCADE,
    )

    question = models.TextField(
        verbose_name=u'Pregunta',
        max_length=200
    )

    answer = models.TextField(
        verbose_name=u'Respuesta',
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    def __str__(self):
        return f'Preguntas {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Preguntas Frecuentes'
        verbose_name_plural = u'Preguntas Frecuentes'
        ordering = ['my_order']


class WebinarContact(models.Model):
    webinar = models.ForeignKey(
        Webinar,
        verbose_name=u'Webinar',
        on_delete=models.CASCADE,
    )

    responsible_reports = models.TextField(
        verbose_name=u'Informes - Responsable',
        max_length=100
    )

    email_reports = models.EmailField(
        verbose_name=u'Informes - Email',
        max_length=100
    )

    mobile_reports = models.TextField(
        verbose_name=u'Informes - Teléfono',
        max_length=20
    )

    responsible_sponsorship = models.TextField(
        verbose_name=u'Informes - Responsable',
        max_length=100
    )

    email_sponsorship = models.EmailField(
        verbose_name=u'Informes - Email',
        max_length=100
    )

    mobile_sponsorship = models.TextField(
        verbose_name=u'Informes - Teléfono',
        max_length=20
    )

    def __str__(self):
        return f'Contactos {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Contactos'
        verbose_name_plural = u'Contactos'


class MediaContent(AbstractSEO):
    title = models.TextField(
        verbose_name='Título'
    )

    seo_url_v2 = models.SlugField(
        verbose_name=u'SEO Url',
        max_length=200
    )

    seo_title_v2 = models.TextField(
        verbose_name=u'SEO Título',
        max_length=60
    )

    def __str__(self):
        return F'Sala de Prensa {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Sala de Prensa'
        verbose_name_plural = u'Sala de Prensa'
        ordering = ['-id']


class MediaContentJournalist(models.Model):
    media_content = models.ForeignKey(
        MediaContent,
        on_delete=models.PROTECT
    )

    title = models.TextField(
        verbose_name=u'Títutlo',
        max_length=100
    )

    description = RichTextUploadingYoutubeField(
        verbose_name=u'Descripción'
    )

    image = models.FileField(
        verbose_name=u'Imagen ',
        upload_to='journalist/image',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png']),
            ImageDimensionsValidator(width=520, height=500)
        ],
        help_text='El ancho debe ser 520px y la altura 500px, los formatos permitidos son JPG Y PNG'
    )

    def __str__(self):
        return F'Periodismo {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Periodismo'
        verbose_name_plural = u'Periodismo'


class MediaContentJournalistSpokesman(models.Model):
    media_content = models.ForeignKey(
        MediaContent,
        on_delete=models.CASCADE
    )

    name = models.TextField(
        verbose_name=u'Nombre',
    )

    place = models.TextField(
        verbose_name=u'Puesto'
    )

    biography = models.FileField(
        verbose_name=u'Bibliografía',
        upload_to='journalist/spokesman',
        validators=[FileTypeValidator(
            allowed_types=['application/pdf', 'application/msword']
        )],
        help_text=u'los formatos permitidos son PDF',
    )

    # image = DynamicUploadImageField(
    #     verbose_name=u'Imagenes'
    # )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    def __str__(self):
        return F'Nuestros Voceros {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Listado Nuestros Voceros'
        verbose_name_plural = u'Listado Nuestros Voceros'
        ordering = ['my_order']


class MediaContentJournalistSpokesmanImage(models.Model):
    journalist = models.ForeignKey(
        MediaContentJournalistSpokesman,
        on_delete=models.CASCADE
    )

    image = models.FileField(
        upload_to='journalist/spokesman/image',
    )

    def __str__(self):
        return f'imagen {self.id}'


class MediaContentJournalistPhoto(models.Model):
    media_content = models.ForeignKey(
        MediaContent,
        on_delete=models.CASCADE
    )

    image = models.FileField(
        verbose_name=u'Imagen ',
        upload_to='journalist/image',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png']),
            ImageDimensionsValidator(width=500, height=500)
        ],
        help_text='El ancho debe ser 500px y la altura 500px, los formatos permitidos son JPG Y PNG'
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    def __str__(self):
        return F'Fotos {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Listado Fotos'
        verbose_name_plural = u'Listado Fotos'
        ordering = ['my_order']


class MediaContentJournalistVideo(models.Model):
    media_content = models.ForeignKey(
        MediaContent,
        on_delete=models.CASCADE
    )

    video = models.FileField(
        verbose_name=u'Imagen ',
        upload_to='journalist/image',
        validators=[
            FileTypeValidator(allowed_types=['video/mp4']),
            # ImageDimensionsValidator(width=1280, height=360)
        ],
        # help_text='El ancho debe ser 1280px y la altura 360px'
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    def __str__(self):
        return F'Videos {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Listado Videos'
        verbose_name_plural = u'Listado Videos'
        ordering = ['my_order']


class MediaContentContact(models.Model):
    media_content = models.ForeignKey(
        MediaContent,
        on_delete=models.CASCADE
    )

    name = models.TextField(
        verbose_name=u'Nombre Completo',
        max_length=100
    )

    email = models.EmailField(
        verbose_name=u'Email',
        max_length=30
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    def __str__(self):
        return F'Contacto {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Contactos'
        verbose_name_plural = u'Contactos'
        ordering = ['my_order']


class New(AbstractSEO):
    title = models.TextField(
        verbose_name=u'Título'
    )

    register_date = models.DateField(
        verbose_name=u'Fecha',
        default=datetime.now
    )

    my_order = models.CharField(
        max_length=1,
        verbose_name=u'Orden - Mosaico',
        choices=NEW_ORDER_CHOICES,
        null=True,
        blank=True
    )

    horizontal_image = models.FileField(
        verbose_name=u'Imagen - horizontal ',
        upload_to='new/image',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png']),
            ImageDimensionsValidator(width=1240, height=630)
        ],
        help_text='El ancho debe ser 1240px y la altura 630px, los formatos permitidos son JPG Y PNG'
    )

    vertical_image = models.FileField(
        verbose_name=u'Imagen - vertical ',
        upload_to='new/image',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png']),
            ImageDimensionsValidator(width=520, height=610)
        ],
        help_text='El ancho debe ser 520px y la altura 610px, los formatos permitidos son JPG Y PNG',
        null=True,
        blank=True
    )

    description = models.TextField(
        verbose_name=u'Descripción Corta'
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
        choices=TEMPLATE_NEW_CHOICES
    )

    related_content = models.BooleanField(
        verbose_name=u'Contenido Relacionado',
        default=False
    )

    def __str__(self):
        return F'Noticias {str(self.id).zfill(4)} - {self.title}'

    class Meta:
        verbose_name = u'Noticias'
        verbose_name_plural = u'Noticias'
        ordering = ['-register_date']


class ContentMediaFirstNew(AbstractContentMedia):
    news = models.ForeignKey(
        New,
        on_delete=models.CASCADE
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentTextFirstNew(AbstractContentText):
    news = models.ForeignKey(
        New,
        on_delete=models.CASCADE
    )


class ContentTextSecondNew(AbstractContentText):
    news = models.ForeignKey(
        New,
        on_delete=models.CASCADE
    )


class ContentTextThirdNew(AbstractContentText):
    news = models.ForeignKey(
        New,
        on_delete=models.CASCADE
    )


class ContentTextFourthNew(AbstractContentText):
    news = models.ForeignKey(
        New,
        on_delete=models.CASCADE
    )


class ContentTextFifthNew(AbstractContentText):
    news = models.ForeignKey(
        New,
        on_delete=models.CASCADE
    )


class ContentTextSixthNew(AbstractContentText):
    news = models.ForeignKey(
        New,
        on_delete=models.CASCADE
    )


class ContentTextSeventhNew(AbstractContentText):
    news = models.ForeignKey(
        New,
        on_delete=models.CASCADE
    )


class ContentGalleryFirstNew(AbstractContentGallery):
    news = models.ForeignKey(
        New,
        on_delete=models.CASCADE
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentGallerySecondNew(AbstractContentGallery):
    news = models.ForeignKey(
        New,
        on_delete=models.CASCADE
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentGalleryThirdNew(AbstractContentGallery):
    news = models.ForeignKey(
        New,
        on_delete=models.CASCADE
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentGalleryFourthNew(AbstractContentGallery):
    news = models.ForeignKey(
        New,
        on_delete=models.CASCADE
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentGalleryFifthNew(AbstractContentGallery):
    news = models.ForeignKey(
        New,
        on_delete=models.CASCADE
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentImageNew(AbstractContentImage):
    news = models.ForeignKey(
        New,
        on_delete=models.CASCADE
    )


class ContentVideoNew(AbstractContentVideo):
    news = models.ForeignKey(
        New,
        on_delete=models.CASCADE
    )


class ContentTextImageFirstNew(AbstractContentTextImage):
    news = models.ForeignKey(
        New,
        on_delete=models.CASCADE
    )


class ContentTextImageSecondNew(AbstractContentTextImage):
    news = models.ForeignKey(
        New,
        on_delete=models.CASCADE
    )


class ContentTextVideoNew(AbstractContentTextVideo):
    news = models.ForeignKey(
        New,
        on_delete=models.CASCADE
    )


class ContentImageTextNew(AbstractContentImageText):
    news = models.ForeignKey(
        New,
        on_delete=models.CASCADE
    )


class ContentVideoTextNew(AbstractContentVideoText):
    news = models.ForeignKey(
        New,
        on_delete=models.CASCADE
    )


class EventManager(models.Manager):
    def raw_as_qs(self, raw_query, params=()):
        """Execute a raw query and return a QuerySet.  The first column in the
        result set must be the id field for the model.
        :type raw_query: str | unicode
        :type params: tuple[T] | dict[str | unicode, T]
        :rtype: django.db.models.query.QuerySet
        """
        cursor = connection.cursor()
        try:
            cursor.execute(raw_query, params)
            return self.filter(id__in=(x[0] for x in cursor))
        finally:
            cursor.close()


class Event(AbstractSEO):
    objects = EventManager()

    title = models.TextField(
        verbose_name=u'Título',
    )

    description = models.TextField(
        verbose_name=u'Descripción Corta'
    )

    theme = models.ForeignKey(
        Theme,
        related_name=u'theme_event',
        verbose_name=u'Temas',
        on_delete=models.PROTECT,
    )

    register_date = models.DateField(
        verbose_name=u'Fecha de Registro',
        auto_now_add=True
    )

    main_image = models.FileField(
        verbose_name=u'Imagen - Principal',
        upload_to='webinar/main_image',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png']),
            ImageDimensionsValidator(width=1240, height=630)
        ],
        help_text='El ancho debe ser 1240px y la altura 630px, los formatos permitidos son JPG Y PNG'
    )

    is_active = models.CharField(
        verbose_name=u'Estado',
        max_length=20,
        choices=IS_ACTIVE_CHOICES,
        default=ACTIVE
    )

    updated_date = models.DateField(
        verbose_name=u'Fecha de Actualización',
        auto_now=True
    )

    def __str__(self):
        return f'{str(self.id).zfill(4)} {self.title}'

    @property
    def register_date_internal(self, format_date="%d/%m/%Y"):
        return self.eventprogram_set.first().eventprogramday_set.first().register_date.strftime(
            format_date) if self.eventprogram_set.exists() else None

    @property
    def register_date_internalv2(self, format_date="%Y-%m-%d"):
        return self.eventprogram_set.first().eventprogramday_set.first().register_date.strftime(
            format_date) if self.eventprogram_set.exists() else None

    def get_last_register_date(self):
        """
        Retrieve the last register_date associated with the event.
        If no register_date is found, return tomorrow's date.
        """
        last_date = (
            EventProgramDay.objects.filter(event_program__event=self)
            .order_by('-register_date')
            .values_list('register_date', flat=True)
            .first()
        )
        if last_date:
            return last_date
        return datetime.now().date() + timedelta(days=1)

    class Meta:
        verbose_name = u'Eventos'
        verbose_name_plural = u'Eventos'


class EventBanner(models.Model):
    event = models.ForeignKey(
        Event,
        verbose_name=u'Event',
        on_delete=models.CASCADE,
    )

    image = models.FileField(
        verbose_name=u'Imagen - Catálogo',
        upload_to='webinar/main_image',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png']),
            ImageDimensionsValidator(width=1280, height=360)
        ],
        help_text='El ancho debe ser 1280px y la altura 360px, los formatos permitidos son JPG Y PNG'
    )

    # color = ColorField(
    #     verbose_name=u'Color Degradado',
    #     default='#FF0000'
    # )

    # color = models.CharField(
    #     verbose_name=u'Degradado',
    #     choices=COLOR_CHOICES,
    #     default=BLUE,
    #     max_length=10
    # )

    def __str__(self):
        return f'Banner {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Banners'
        verbose_name_plural = u'Banners'


class EventInformationTagging(models.Model):
    event = models.ForeignKey(
        "mediacontents.Event",
        on_delete=models.CASCADE,
        null=True
    )
    name = models.TextField(
        verbose_name='Nombre'
    )

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = 'Dirigido'
        verbose_name_plural = 'Dirigido'


class EventInformationTaggingFirst(models.Model):
    event = models.ForeignKey(
        "mediacontents.Event",
        on_delete=models.CASCADE,
        null=True
    )
    name = models.TextField(
        verbose_name='Nombre'
    )

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = 'Beneficios - Viñetas'
        verbose_name_plural = 'Beneficios - Viñetas'


class EventInformationTaggingSecond(models.Model):
    event = models.ForeignKey(
        "mediacontents.Event",
        on_delete=models.CASCADE,
        null=True
    )
    name = models.TextField(
        verbose_name='Nombre'
    )

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = 'Estructura - Viñetas'
        verbose_name_plural = 'Estructura 1 - Viñetas'


class EventInformation(models.Model):
    event = models.ForeignKey(
        Event,
        verbose_name=u'Event',
        on_delete=models.CASCADE,
    )

    description = RichTextUploadingYoutubeField(
        verbose_name=u'Descripción'
    )

    tagging = models.TextField(
        verbose_name=u'Dirigido a'
    )

    benefit = models.TextField(
        verbose_name=u'Beneficios'
    )

    image_benefit = models.FileField(
        verbose_name=u'Beneficios - Imagen',
        upload_to='event/image_benefit',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png']),
            ImageDimensionsValidator(width=520, height=500)
        ],
        help_text='El ancho debe ser 520px y la altura 500px, los formatos permitidos son JPG Y PNG'
    )

    tagging_benefit = models.TextField(
        verbose_name=u'Beneficios - Viñetas'
    )

    structure = models.TextField(
        verbose_name=u'Estructura - Título'
    )

    image_structure = models.FileField(
        verbose_name=u'Estructura - Imagen',
        upload_to='event/image_structure',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png']),
            ImageDimensionsValidator(width=520, height=500)
        ],
        help_text='El ancho debe ser 520px y la altura 500px, los formatos permitidos son JPG Y PNG'
    )

    tagging_structure = models.TextField(
        verbose_name=u'Estructura - Viñetas'
    )

    # text = RichTextUploadingYoutubeField(
    #     verbose_name=u'Liston Inferior'
    # )

    def __str__(self):
        return f'Información {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Información'
        verbose_name_plural = u'Información'


class EventProgram(models.Model):
    event = models.ForeignKey(
        Event,
        verbose_name=u'Event',
        on_delete=models.CASCADE,
    )

    text = RichTextUploadingYoutubeField(
        verbose_name=u'Texto Listón'
    )

    def __str__(self):
        return f'Programa {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Programa'
        verbose_name_plural = u'Programa'


class EventProgramDay(models.Model):
    event_program = models.ForeignKey(
        EventProgram,
        verbose_name=u'Event Program',
        on_delete=models.CASCADE,
    )

    register_date = models.DateField(
        verbose_name=u'Fecha',
        default=datetime.now
    )

    text = models.TextField(
        verbose_name=u'Texto'
    )

    # my_order = models.PositiveIntegerField(
    #     verbose_name=u'Orden',
    #     default=0, blank=False, null=False)

    def __str__(self):
        return f'Dia {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Dia'
        verbose_name_plural = u'Dia'


class EventProgramDaySchedule(models.Model):
    event_program_day = models.ForeignKey(
        EventProgramDay,
        verbose_name=u'Event Program Day',
        on_delete=models.CASCADE,
    )
    schedule = models.TextField(
        verbose_name=u'Horario'
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    def __str__(self):
        return f'Listado de Horario {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Listado de Horario'
        verbose_name_plural = u'Listado de Horario'
        ordering = ['my_order']


class EventProgramDayScheduleDetail(models.Model):
    event_program_day_schedule = models.ForeignKey(
        EventProgramDaySchedule,
        verbose_name=u'Event Program Day Schedule',
        on_delete=models.CASCADE,
    )

    text = RichTextUploadingYoutubeField(
        verbose_name=u'Liston Inferior'
    )

    image = models.FileField(
        verbose_name=u'Imagen',
        upload_to='event/image_structure',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png']),
            ImageDimensionsValidator(width=180, height=180)
        ],
        help_text='El ancho debe ser 180px y la altura 180px, los formatos permitidos son JPG Y PNG',
        null=True,
        blank=True
    )

    icon = models.FileField(
        verbose_name=u'Imagen Bandera',
        upload_to='event/image_structure/icon',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png']),
            ImageDimensionsValidator(width=15, height=15)
        ],
        help_text='El ancho debe ser 15px y la altura 15px, los formatos permitidos son JPG Y PNG',
        null=True,
        blank=True
    )

    country = models.CharField(
        verbose_name=u'Paises',
        max_length=10,
        null=True,
        blank=True
    )

    linkedin = models.TextField(
        verbose_name=u'Linkedin',
        null=True,
        blank=True
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    def __str__(self):
        return f'Listado Detalle del Horario {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Listado Detalle del Horario'
        verbose_name_plural = u'Listado Detalle del Horario'
        ordering = ['my_order']


class EventInscription(models.Model):
    event = models.ForeignKey(
        Event,
        verbose_name=u'Event',
        on_delete=models.CASCADE,
    )

    title = models.TextField(
        verbose_name=u'Título'
    )

    note = models.TextField(
        verbose_name=u'Nota pie - tarifas'
    )

    considerations = RichTextUploadingYoutubeField(
        verbose_name=u'Consideraciones'
    )

    def __str__(self):
        return f'Inscribete {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Inscribete'
        verbose_name_plural = u'Inscribete'


class EventInscriptionTariff(models.Model):
    event_inscription = models.ForeignKey(
        EventInscription,
        verbose_name=u'Event',
        on_delete=models.CASCADE,
    )

    tariff = models.TextField(
        verbose_name=u'Tarifa'
    )

    individual = models.TextField(
        verbose_name=u'Individual'
    )

    comparative = models.TextField(
        verbose_name=u'Corporativo'
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    def __str__(self):
        return f'Listado Tarifario {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Listado Tarifario'
        verbose_name_plural = u'Listado Tarifario'
        ordering = ['my_order']


class EventSponsors(models.Model):
    event = models.ForeignKey(
        Event,
        verbose_name=u'Event',
        on_delete=models.CASCADE,
    )

    text = RichTextUploadingYoutubeField(
        verbose_name=u'Liston Superior'
    )

    category_one_name = models.TextField(
        verbose_name=u'Categoría 1 - Nombre'
    )
    category_one_invest = models.TextField(
        verbose_name=u'Categoría 1 - Inversión'
    )
    category_two_name = models.TextField(
        verbose_name=u'Categoría 2 - Nombre',
        null=True,
        blank=True
    )
    category_two_invest = models.TextField(
        verbose_name=u'Categoría 2 - Inversión',
        null=True,
        blank=True
    )
    category_three_name = models.TextField(
        verbose_name=u'Categoría 3 - Nombre',
        null=True,
        blank=True
    )
    category_three_invest = models.TextField(
        verbose_name=u'Categoría 3 - Inversión',
        null=True,
        blank=True
    )
    category_four_name = models.TextField(
        verbose_name=u'Categoría 4 - Nombre',
        null=True,
        blank=True
    )
    category_four_invest = models.TextField(
        verbose_name=u'Categoría 4 - Inversión',
        null=True,
        blank=True
    )

    def __str__(self):
        return f'Auspiciadores {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Auspiciadores'
        verbose_name_plural = u'Auspiciadores'


class EventSponsorsDetail(models.Model):
    event_sponsor = models.ForeignKey(
        EventSponsors,
        verbose_name=u'Event Sponsor',
        on_delete=models.CASCADE,
    )

    about = models.TextField(
        verbose_name=u'Qué incluye',
        null=True
    )

    category_one = models.BooleanField(
        verbose_name=u'Categoría 1',
        default=False
    )

    category_two = models.BooleanField(
        verbose_name=u'Categoría 2',
        default=False
    )

    category_three = models.BooleanField(
        verbose_name=u'Categoría 3',
        default=False
    )

    category_four = models.BooleanField(
        verbose_name=u'Categoría 4',
        default=False
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    def __str__(self):
        return f'Listado Detalle de Categorías Auspiciador {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Listado Detalle de Categorías Auspiciador'
        verbose_name_plural = u'Listado Detalle de Categorías Auspiciador'
        ordering = ['my_order']


class EventSponsorsList(models.Model):
    event_sponsor = models.ForeignKey(
        EventSponsors,
        verbose_name=u'Event Sponsor',
        on_delete=models.CASCADE,
    )

    name = models.TextField(
        verbose_name=u'Nombre'
    )

    category = models.CharField(
        verbose_name=u'Categoría',
        max_length=1,
        choices=CATEGORY_ORDER_CHOICES
    )

    url = models.URLField(
        verbose_name=u'URL'
    )

    text = models.TextField(
        verbose_name=u'Texto'
    )

    image = models.FileField(
        verbose_name=u'Imagen',
        upload_to='webinar/main_image',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png']),
            ImageDimensionsValidator(width=350, height=310)
        ],
        help_text='El ancho debe ser 350px y la altura 310px, los formatos permitidos son JPG Y PNG'
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    def __str__(self):
        return f'Listado de Auspiciadores {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Listado de Auspiciadores'
        verbose_name_plural = u'Listado de Auspiciadores'
        ordering = ['my_order']


class EventContact(models.Model):
    event = models.ForeignKey(
        Event,
        verbose_name=u'Event',
        on_delete=models.CASCADE,
    )

    report_responsable = models.TextField(
        verbose_name=u'Informes - Responsable'
    )

    report_email = models.EmailField(
        verbose_name=u'Informes - Email'
    )

    # report_mobile = models.CharField(
    #     verbose_name=u'Informes - Teléfono',
    #     validators=[MinLengthValidator(9)],
    #     max_length=9
    # )

    auspice_responsable = models.TextField(
        verbose_name=u'Auspicios - Responsable'
    )

    auspice_email = models.EmailField(
        verbose_name=u'Auspicios - Email'
    )

    # auspice_mobile = models.CharField(
    #     verbose_name=u'Auspicios - Teléfono',
    #     validators=[MinLengthValidator(9)],
    #     max_length=9
    # )

    def __str__(self):
        return f'Contacto {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Contacto'
        verbose_name_plural = u'Contacto'


class EventRegister(models.Model):
    register_date = models.DateField(
        verbose_name=u'Fecha',
        default=datetime.now
    )

    event = models.ForeignKey(
        Event,
        verbose_name=u'Evento',
        on_delete=models.SET_NULL,
        null=True
    )

    name = models.TextField(
        verbose_name=u'Nombre Responsable'
    )

    phone = models.TextField(
        verbose_name=u'Teléfono',
        validators=[MinLengthValidator(6)],
        max_length=7
    )

    annexed = models.TextField(
        verbose_name=u'Anexo'
    )

    mobile = models.TextField(
        verbose_name=u'Celular',
        validators=[MinLengthValidator(9)],
        max_length=9
    )

    main_email = models.EmailField(
        verbose_name=u'Correo Responsable'
    )

    secondary_email = models.EmailField(
        verbose_name=u'Correo Facturación'
    )

    business_name = models.TextField(
        verbose_name=u'Razón Social',
        null=True,
        blank=True
    )

    ruc = models.CharField(
        verbose_name=u'RUC',
        max_length=11,
        null=True,
        blank=True
    )

    address = models.TextField(
        verbose_name=u'Domicilio Laboral',
        null=True,
        blank=True
    )

    state = models.CharField(
        verbose_name=u'Estado',
        choices=STATE_CONTACT,
        default=REGISTERED,
        max_length=15
    )

    note = models.TextField(
        verbose_name=u'Notas ASBANC',
        null=True,
        blank=True
    )

    facebook = models.BooleanField(
        verbose_name=u'Facebook',
        default=False
    )

    linkedin = models.BooleanField(
        verbose_name=u'Linkedin',
        default=False
    )
    twitter = models.BooleanField(
        verbose_name=u'Twitter',
        default=False
    )
    web = models.BooleanField(
        verbose_name=u'Otras webs',
        default=False
    )

    other = models.BooleanField(
        verbose_name=u'Otros',
        default=False
    )

    sale_order = models.BooleanField(
        verbose_name=u'Orden de Compra',
        default=True,
        null=True,
        blank=True
    )

    def __str__(self):
        return f'{str(self.id).zfill(4)}'

    @property
    def code(self):
        return f'{str(self.id).zfill(4)}'

    @staticmethod
    def generate_report(event_registers):
        route = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

        file = f'{route}/static/file/event_register_report_template.xlsx'
        workbook = openpyxl.load_workbook(filename=file)
        worksheet = workbook.active

        row = 3
        for classification in event_registers:
            cell = worksheet.cell(row=row, column=1)
            cell.value = classification.code

            cell = worksheet.cell(row=row, column=2)
            cell.value = classification.register_date.strftime("%d/%m/%Y")

            cell = worksheet.cell(row=row, column=3)
            cell.value = classification.event.title if classification.event else '-'

            cell = worksheet.cell(row=row, column=4)
            cell.value = classification.name

            cell = worksheet.cell(row=row, column=5)
            cell.value = classification.phone

            cell = worksheet.cell(row=row, column=6)
            cell.value = classification.annexed

            cell = worksheet.cell(row=row, column=7)
            cell.value = classification.mobile

            cell = worksheet.cell(row=row, column=8)
            cell.value = classification.main_email

            cell = worksheet.cell(row=row, column=9)
            cell.value = classification.secondary_email

            cell = worksheet.cell(row=row, column=10)
            cell.value = classification.business_name

            cell = worksheet.cell(row=row, column=11)
            cell.value = classification.ruc

            cell = worksheet.cell(row=row, column=12)
            cell.value = classification.address

            cell = worksheet.cell(row=row, column=13)
            cell.value = classification.note

            cell = worksheet.cell(row=row, column=14)
            cell.value = classification.get_state_display()

            cell = worksheet.cell(row=row, column=15)
            cell.value = classification.facebook

            cell = worksheet.cell(row=row, column=16)
            cell.value = classification.linkedin

            cell = worksheet.cell(row=row, column=17)
            cell.value = classification.twitter

            cell = worksheet.cell(row=row, column=18)
            cell.value = classification.web

            cell = worksheet.cell(row=row, column=19)
            cell.value = classification.other

            for customer in classification.eventregistercustomers_set.all():
                cell = worksheet.cell(row=row, column=20)
                cell.value = customer.tariff

                cell = worksheet.cell(row=row, column=21)
                cell.value = customer.name

                cell = worksheet.cell(row=row, column=22)
                cell.value = customer.last_name

                cell = worksheet.cell(row=row, column=23)
                cell.value = customer.get_gender_display()

                cell = worksheet.cell(row=row, column=24)
                cell.value = customer.document_number

                cell = worksheet.cell(row=row, column=25)
                cell.value = customer.business_name

                cell = worksheet.cell(row=row, column=26)
                cell.value = customer.place

                cell = worksheet.cell(row=row, column=27)
                cell.value = customer.address

                cell = worksheet.cell(row=row, column=28)
                cell.value = customer.district

                cell = worksheet.cell(row=row, column=29)
                cell.value = customer.province

                cell = worksheet.cell(row=row, column=30)
                cell.value = customer.country

                cell = worksheet.cell(row=row, column=31)
                cell.value = customer.phone

                cell = worksheet.cell(row=row, column=32)
                cell.value = customer.annexed

                cell = worksheet.cell(row=row, column=33)
                cell.value = customer.mobile

                cell = worksheet.cell(row=row, column=34)
                cell.value = customer.main_email

                row += 1

        workbook.close()
        response = HttpResponse(content=save_virtual_workbook(workbook),
                                content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
        response['Content-Disposition'] = 'attachment; filename="solicitud-de-incripción-de-evento.xlsx"'

        return response

    class Meta:
        verbose_name = u'Solicitudes de Inscripción al Evento'
        verbose_name_plural = u'Solicitudes de Inscripción al Evento'


class EventRegisterCustomers(models.Model):
    event_register = models.ForeignKey(
        EventRegister,
        verbose_name=u'Evento Registro',
        on_delete=models.CASCADE,
        null=True
    )

    tariff = models.CharField(
        verbose_name=u'Tarifa',
        max_length=20,
        # choices=TARIFF_CHOICES,
        # default=ANTICIPATED
    )

    name = models.TextField(
        verbose_name=u'Nombres'
    )

    last_name = models.TextField(
        verbose_name=u'Apellidos'
    )

    gender = models.CharField(
        verbose_name=u'Género',
        choices=GENDER_CHOICES,
        default=MALE,
        max_length=10,
        null=True,
        blank=True
    )

    document_number = models.CharField(
        verbose_name=u'DNI',
        validators=[MinLengthValidator(8)],
        max_length=8,
        null=True,
        blank=True
    )

    business_name = models.TextField(
        verbose_name=u'Empresa',
        null=True,
        blank=True
    )

    place = models.TextField(
        verbose_name=u'Cargo',
        null=True,
        blank=True
    )

    address = models.TextField(
        verbose_name=u'Dirección',
        null=True,
        blank=True,
    )

    district = models.TextField(
        verbose_name=u'Distrito',
    )

    province = models.TextField(
        verbose_name=u'Provincia',
    )

    country = models.TextField(
        verbose_name=u'Paises',
        null=True,
        blank=True
    )

    phone = models.TextField(
        verbose_name=u'Teléfono',
        validators=[MinLengthValidator(6)],
        max_length=7,
        null=True,
        blank=True
    )

    annexed = models.TextField(
        verbose_name=u'Anexo',
        null=True,
        blank=True
    )

    mobile = models.TextField(
        verbose_name=u'Celular',
        validators=[MinLengthValidator(9)],
        max_length=9
    )

    main_email = models.EmailField(
        verbose_name=u'Email'
    )

    def __str__(self):
        return f'{str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Listado de Participantes '
        verbose_name_plural = u'Listado de Participantes'
