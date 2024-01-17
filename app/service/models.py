from django.db import models
from datetime import datetime
from upload_validator import FileTypeValidator
from app.commons.models import (AbstractSEO, AbstractContentText, AbstractContentGallery, AbstractContentImage,
                                AbstractContentVideo, AbstractContentTextImage, AbstractContentTextVideo,
                                AbstractContentImageText, AbstractContentVideoText)
from app.commons.constants import STATUS_CHOICES, WAIT, TEMPLATE_1, TEMPLATE_SERVICE_CHOICES
from app.commons.validators import ImageDimensionsValidator


class Types(models.Model):
    name = models.TextField(
        verbose_name=u'Nombre',
        # unique=True
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    # email = models.EmailField(
    #     verbose_name=u'Buzón Destino'
    # )

    def __str__(self):
        return f"{self.name}"

    class Meta:
        verbose_name = u'Tipo'
        verbose_name_plural = u'Tipo'
        ordering = ['my_order']


class Services(AbstractSEO):
    title = models.TextField(
        verbose_name=u'Título',
        null=True
    )

    type = models.ForeignKey(
        Types,
        verbose_name=u'Tipo',
        on_delete=models.PROTECT
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    register_date = models.DateField(
        default=datetime.now,
        verbose_name=u'Fecha de Registro'
    )

    image = models.FileField(
        verbose_name=u'Imagen',
        upload_to='services/image',
        validators=[FileTypeValidator(
            allowed_types=['image/jpeg', 'image/png']
        ), ImageDimensionsValidator(width=1240, height=630)],
        help_text=u'El ancho debe ser 1240px y la altura 630px, los formatos permitidos son JPG Y PNG'
    )

    file = models.FileField(
        verbose_name=u'Brochure',
        upload_to='services/file',
        validators=[FileTypeValidator(
            allowed_types=['application/pdf', 'application/msword']
        )],
        help_text=u'los formatos permitidos son PDF',
        blank=True,
        null=True
    )

    description = models.TextField(
        verbose_name=u'Descripción Corta',
        null=True,
        max_length=400,
    )

    is_active = models.BooleanField(
        verbose_name=u'Estado',
        default=True
    )

    template = models.CharField(
        verbose_name=u'Plantilla',
        max_length=1,
        default=TEMPLATE_1,
        choices=TEMPLATE_SERVICE_CHOICES
    )

    def __str__(self):
        return f"{self.title}"

    class Meta:
        verbose_name = u'Servicios'
        verbose_name_plural = u'Servicios'
        ordering = ['my_order']


class ContentTextFirstServices(AbstractContentText):
    services = models.ForeignKey(
        Services,
        on_delete=models.CASCADE
    )


class ContentTextSecondServices(AbstractContentText):
    services = models.ForeignKey(
        Services,
        on_delete=models.CASCADE
    )

    title = models.TextField(
        verbose_name=u'Título',
        null=True
    )


class ContentTextThirdServices(AbstractContentText):
    services = models.ForeignKey(
        Services,
        on_delete=models.CASCADE
    )


class ContentTextFourthServices(AbstractContentText):
    services = models.ForeignKey(
        Services,
        on_delete=models.CASCADE
    )


class ContentTextFifthServices(AbstractContentText):
    services = models.ForeignKey(
        Services,
        on_delete=models.CASCADE
    )


class ContentTextSixthServices(AbstractContentText):
    services = models.ForeignKey(
        Services,
        on_delete=models.CASCADE
    )


class ContentTextSeventhServices(AbstractContentText):
    services = models.ForeignKey(
        Services,
        on_delete=models.CASCADE
    )


class ContentGalleryFirstServices(AbstractContentGallery):
    services = models.ForeignKey(
        Services,
        on_delete=models.CASCADE
    )
    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentGallerySecondServices(AbstractContentGallery):
    services = models.ForeignKey(
        Services,
        on_delete=models.CASCADE
    )
    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentGalleryThirdServices(AbstractContentGallery):
    services = models.ForeignKey(
        Services,
        on_delete=models.CASCADE
    )
    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentGalleryFourthServices(AbstractContentGallery):
    services = models.ForeignKey(
        Services,
        on_delete=models.CASCADE
    )
    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentGalleryFifthServices(AbstractContentGallery):
    services = models.ForeignKey(
        Services,
        on_delete=models.CASCADE
    )
    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentImageServices(AbstractContentImage):
    services = models.ForeignKey(
        Services,
        on_delete=models.CASCADE
    )


class ContentVideoServices(AbstractContentVideo):
    services = models.ForeignKey(
        Services,
        on_delete=models.CASCADE
    )


class ContentTextImageFirstServices(AbstractContentTextImage):
    services = models.ForeignKey(
        Services,
        on_delete=models.CASCADE
    )

    title = models.TextField(
        verbose_name=u'Título',
        null=True
    )


class ContentTextImageSecondServices(AbstractContentTextImage):
    services = models.ForeignKey(
        Services,
        on_delete=models.CASCADE
    )


class ContentTextVideo(AbstractContentTextVideo):
    services = models.ForeignKey(
        Services,
        on_delete=models.CASCADE
    )


class ContentImageTextServices(AbstractContentImageText):
    services = models.ForeignKey(
        Services,
        on_delete=models.CASCADE
    )


class ContentVideoText(AbstractContentVideoText):
    services = models.ForeignKey(
        Services,
        on_delete=models.CASCADE
    )


class ButtonItemService(models.Model):
    LEFT = 'LEFT'
    CENTER = 'CENTER'
    BLUE = 'BLUE'
    MAGENTA = 'MAGENTA'

    TYPE_CHOICES = (
        (LEFT, 'Izquierda'),
        (CENTER, 'Centro')
    )

    COLOR_CHOICES = (
        (BLUE, 'AZUL'),
        (MAGENTA, 'MAGENTA'),
    )

    services = models.ForeignKey(
        Services,
        on_delete=models.CASCADE,
        
    )

    name = models.CharField(
        verbose_name=u'Nombre',
        max_length=15
    )

    url = models.URLField(
        verbose_name='URL'
    )

    type = models.CharField(
        verbose_name='Color',
        choices=COLOR_CHOICES,
        max_length=15
    )

    def __str__(self):
        return f"{self.name}"

    class Meta:
        verbose_name = u'Boton'
        verbose_name_plural = u'Boton'


class Contacts(models.Model):
    name = models.TextField(
        verbose_name=u'Nombre Completo',
    )

    # last_name = models.TextField(
    #     verbose_name=u'Apellidos',
    # )

    mobile = models.TextField(
        verbose_name=u'Télefono',
        max_length=9
    )

    email = models.EmailField(
        verbose_name=u'Correo'
    )

    comment = models.TextField(
        verbose_name=u'Comentario'
    )

    type = models.ForeignKey(
        Types,
        verbose_name=u'Tipo',
        on_delete=models.CASCADE
    )

    service = models.ForeignKey(
        Services,
        verbose_name=u'Servicio',
        on_delete=models.SET_NULL,
        null=True
    )

    register_date = models.DateField(
        verbose_name=u'Fecha de Registro',
        auto_now_add=True
    )

    updated_date = models.DateField(
        verbose_name=u'Fecha de Actualización',
        auto_now=True
    )

    updated_user = models.TextField(
        verbose_name=u'Actualizado por'
    )

    asbanc_comment = models.TextField(
        verbose_name=u'Comentario ASBANC'
    )

    status = models.CharField(
        verbose_name=u'Estado',
        max_length=15,
        choices=STATUS_CHOICES,
        default=WAIT
    )

    def __str__(self):
        return f"{self.name}"

    class Meta:
        verbose_name = u'Solicitudes de Contacto'
        verbose_name_plural = u'Solicitudes de Contacto'
