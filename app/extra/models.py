from django.db import models
from django.core.validators import MinLengthValidator
from upload_validator import FileTypeValidator

from django.dispatch import receiver
from django.db.models.signals import post_save
from .mailer import SendMail
from django.conf import settings
from app.commons.models import AbstractSEO
from app.commons.constants import ORIGIN_SEO_CHOICES, HOME

import uuid


class Email(models.Model):
    BILL = 'BILL'
    PASSWORD = 'PASSWORD'
    COMPLAINTS_BOOK = 'COMPLAINTS_BOOK'
    TYPE_CHOICES = (
        (COMPLAINTS_BOOK, u'Libro de Reclamaciones'),
        (PASSWORD, 'Contraseña')
    )

    email_to = models.EmailField(
        verbose_name=u'Email',
        blank=False,
        db_index=True
    )

    data = models.TextField(
        verbose_name=u'Contenido',
        blank=True,
    )

    subject = models.CharField(
        verbose_name=u'Asunto',
        max_length=100,
        blank=True,
        null=True
    )

    template = models.CharField(
        verbose_name=u'Template',
        blank=False,
        max_length=50
    )

    attachments = models.TextField(
        verbose_name=u'Archivo',
        null=True
    )

    type = models.CharField(
        verbose_name=u'Tipo',
        blank=False,
        max_length=30,
        choices=TYPE_CHOICES,
        default=BILL
    )

    created_at = models.DateTimeField(
        verbose_name=u'Fecha de Creación',
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        verbose_name=u'Fecha de Actualización',
        auto_now=True
    )

    class Meta:
        verbose_name = u'Email'

    def __str__(self):
        return f'{self.email_to}: {self.subject}'


@receiver(post_save, sender=Email, dispatch_uid="email_post_save")
def save_email(sender, instance, created, **kwargs):
    # if created:
    sendmail = SendMail(
        attachments=instance.attachments,
        subject=instance.subject,
        body=instance.data,
        from_email=f'{settings.SENDGRID_EMAIL}',
        to=instance.email_to)
    sendmail.send_mail()


class ComplaintBook(models.Model):
    DNI = 'DNI'
    CE = 'CE'
    RUC = 'RUC'
    PASSPORT = 'PASSPORT'

    DOCUMENT_CHOICES = (
        (DNI, 'DNI'),
        (CE, 'CE'),
        (RUC, 'RUC'),
        (PASSPORT, 'PASAPORTE'),
    )

    MOVISTAR = 'MOVISTAR'
    CLARO = 'CLARO'
    ENTEL = 'ENTEL'
    BITEL = 'BITEL'

    MOBILE_CHOICES = (
        (MOVISTAR, 'MOVISTAR'),
        (CLARO, 'CLARO'),
        (ENTEL, 'ENTEL'),
        (BITEL, 'BITEL'),
    )

    is_adult = models.BooleanField(
        verbose_name=u'Es menor de edad?',
        default=True
    )

    document_type = models.CharField(
        verbose_name=u'Tipo de Documento',
        choices=DOCUMENT_CHOICES,
        max_length=10,
        default=DNI
    )

    document_number = models.CharField(
        verbose_name=u'Numero de Documento',
        validators=[MinLengthValidator(8)],
        max_length=15
    )

    name = models.TextField(
        verbose_name=u'Nombre'
    )

    first_last_name = models.TextField(
        verbose_name=u'Primer Apellido'
    )

    second_last_name = models.TextField(
        verbose_name=u'Segundo Apellido',
        blank=True,
        null=True
    )

    representative_document_type = models.CharField(
        verbose_name=u'Tipo de Documento',
        choices=DOCUMENT_CHOICES,
        max_length=3,
        default=DNI,
        null=True,
        blank=True
    )

    representative_document_number = models.CharField(
        verbose_name=u'Numero de Documento',
        validators=[MinLengthValidator(8)],
        max_length=12,
        null=True,
        blank=True
    )

    representative_name = models.TextField(
        verbose_name=u'Nombre',
        null=True,
        blank=True
    )

    representative_first_last_name = models.TextField(
        verbose_name=u'Primer Apellido',
        null=True,
        blank=True
    )

    representative_second_last_name = models.TextField(
        verbose_name=u'Segundo Apellido',
        blank=True,
        null=True
    )

    is_a_business = models.BooleanField(
        verbose_name=u'Representa a una Empresa?'
    )

    ruc = models.TextField(
        verbose_name=u'RUC',
        null=True,
        blank=True
    )

    business_name = models.TextField(
        verbose_name=u'Razón Social',
        null=True,
        blank=True
    )

    email = models.EmailField(
        verbose_name=u'Email'
    )

    phone = models.CharField(
        verbose_name=u'Teléfono Fijo',
        validators=[MinLengthValidator(7)],
        max_length=9,
        null=True,
        blank=True
    )

    mobile = models.CharField(
        verbose_name=u'Celular',
        validators=[MinLengthValidator(9)],
        max_length=9
    )

    mobile_type = models.CharField(
        verbose_name=u'Operador',
        choices=MOBILE_CHOICES,
        default=MOVISTAR,
        max_length=10
    )

    address = models.TextField(
        verbose_name=u'Dirección Actual',
        null=True,
        blank=True
    )

    reference = models.TextField(
        verbose_name=u'Referencia',
        null=True,
        blank=True
    )

    send_to_email = models.BooleanField(
        verbose_name=u'Email',
        default=False
    )

    send_to_card = models.BooleanField(
        verbose_name=u'Carta a dirección',
        default=False
    )

    service = models.TextField(
        verbose_name=u'Servicio'
    )

    is_claim = models.BooleanField(
        verbose_name=u'Reclamo'
    )

    is_complaint = models.BooleanField(
        verbose_name=u'Queja'
    )

    detail = models.TextField(
        verbose_name=u'Detalle'
    )

    uuid = models.UUIDField(
        default=uuid.uuid4,
        editable=False
    )

    created_at = models.DateTimeField(
        verbose_name=u'Fecha de Creación',
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        verbose_name=u'Fecha de Actualización',
        auto_now=True
    )

    @property
    def get_full_name(self):
        return f'{self.name} {self.first_last_name} {self.second_last_name}'

    class Meta:
        verbose_name = u'Libro de Reclamaciones'

    def __str__(self):
        return f'{self.name} {self.first_last_name} {self.second_last_name}'


class ComplaintBookFile(models.Model):
    complain_book = models.ForeignKey(
        ComplaintBook,
        on_delete=models.PROTECT
    )

    file = models.FileField(
        verbose_name=u'Archivo',
        validators=[
            FileTypeValidator(
                allowed_types=['image/jpeg', 'image/png', 'image/gif', 'application/pdf', 'application/msword',
                               'application/vnd.ms-excel']),
        ],
        null=True,
        blank=True
    )

    class Meta:
        verbose_name = u'Libro de Reclamaciones Archivos'

    def __str__(self):
        return f'{self.id}'


class SEO(AbstractSEO):
    """ This model save SEO information from the 8 main web menu. It's not used to other funtions  """
    origin = models.CharField(
        verbose_name=u'Origen',
        max_length=15,
        choices=ORIGIN_SEO_CHOICES,
        default=HOME
    )

    class Meta:
        verbose_name = u'SEO'

    def __str__(self):
        return f'{self.seo_url}'


class Gallery(models.Model):

    name = models.TextField(
        verbose_name=u'Nombre'
    )

    image = models.FileField(
        verbose_name=u'Imagenes',
        validators=[
            FileTypeValidator(
                allowed_types=['image/jpeg', 'image/png']),
        ],
        null=True,
        blank=True
    )

    class Meta:
        verbose_name = u'Imagenes'

    def __str__(self):
        return f'{self.image.name}'
