from django.db import models
from datetime import datetime
from upload_validator import FileTypeValidator
from app.commons.fields import RichTextUploadingYoutubeField
from app.commons.models import (AbstractSEO, AbstractContentText, AbstractContentGallery, AbstractContentImage,
                                AbstractContentVideo,
                                AbstractContentTextImage, AbstractContentTextVideo, AbstractContentImageText,
                                AbstractContentVideoText, AbstractContentTitleText)
from app.commons.constants import (TRIMESTER_CHOICES, TYPE_LIST_BANKING_REPORT, URL, IS_ACTIVE_CHOICES, ACTIVE,
                                   TEMPLATE_1, TEMPLATE_6, TEMPLATE_LIST_BANCKING_CHOICES)


class Rates(AbstractSEO):
    text = RichTextUploadingYoutubeField(
        verbose_name=u'Texto',
        blank=True,
        null=True,
    )

    title_limabor = models.TextField(
        verbose_name=u'Tasas Limabor - Etiqueta',
    )

    file_limabor = models.FileField(
        verbose_name=u'Tasas Limabor - Archivo',
        upload_to='rates/file',
        validators=[FileTypeValidator(
            allowed_types=['application/pdf', 'application/msword',
                           'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
                           'application/vnd.ms-excel']
        )],
        help_text=u'los formatos permitidos son PDF/Excel',
    )

    title_limabor_second = models.TextField(
        verbose_name=u'Tasas Limabor - Etiqueta (Opcional)',
        blank=True,
        null=True
    )

    file_limabor_second = models.FileField(
        verbose_name=u'Tasas Limabor - Archivo(Opcional)',
        upload_to='rates/file',
        validators=[FileTypeValidator(
            allowed_types=['application/pdf', 'application/msword',
                           'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
                           'application/vnd.ms-excel']
        )],
        help_text=u'los formatos permitidos son PDF/Excel',
        null=True,
        blank=True
    )

    title_limabor_third = models.TextField(
        verbose_name=u'Tasas Limabor - Etiqueta (Opcional)',
        blank=True,
        null=True
    )

    file_limabor_third = models.FileField(
        verbose_name=u'Tasas Limabor - Archivo(Opcional)',
        upload_to='rates/file',
        validators=[FileTypeValidator(
            allowed_types=['application/pdf', 'application/msword',
                           'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
                           'application/vnd.ms-excel']
        )],
        help_text=u'los formatos permitidos son PDF/Excel',
        null=True,
        blank=True
    )

    title_limabor_fourth = models.TextField(
        verbose_name=u'Tasas Limabor - Etiqueta (Opcional)',
        blank=True,
        null=True
    )

    file_limabor_fourth = models.FileField(
        verbose_name=u'Tasas Limabor - Archivo(Opcional)',
        upload_to='rates/file',
        validators=[FileTypeValidator(
            allowed_types=['application/pdf', 'application/msword',
                           'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
                           'application/vnd.ms-excel']
        )],
        help_text=u'los formatos permitidos son PDF/Excel',
        null=True,
        blank=True
    )

    title_limabor_fifth = models.TextField(
        verbose_name=u'Tasas Limabor - Etiqueta (Opcional)',
        blank=True,
        null=True
    )

    file_limabor_fifth = models.FileField(
        verbose_name=u'Tasas Limabor - Archivo(Opcional)',
        upload_to='rates/file',
        validators=[FileTypeValidator(
            allowed_types=['application/pdf', 'application/msword',
                           'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
                           'application/vnd.ms-excel']
        )],
        help_text=u'los formatos permitidos son PDF/Excel',
        null=True,
        blank=True
    )

    title_evolution = models.TextField(
        verbose_name=u'Evolución Tasas Limabor - Etiqueta',
    )

    file_evolution = models.FileField(
        verbose_name=u'Evolución Tasas Limabor - Archivo',
        upload_to='rates/file',
        validators=[FileTypeValidator(
            allowed_types=['application/pdf', 'application/msword',
                           'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
                           'application/vnd.ms-excel'
                           ]
        )],
        help_text=u'los formatos permitidos son PDF/Excel',
    )
    updated_date = models.DateField(
        verbose_name=u'Fecha de Actualización',
        default=datetime.now
    )

    def __str__(self):
        return f"Tasa - {self.id}"

    class Meta:
        verbose_name = u'Tasa limabor'
        verbose_name_plural = u'Tasa limabor'


class TrimesterReports(AbstractSEO):
    text = RichTextUploadingYoutubeField(
        verbose_name=u'Texto',
        blank=True,
        null=True,
    )

    updated_date = models.DateField(
        verbose_name=u'Fecha de Actualización',
        auto_now_add=True,
    )

    def __str__(self):
        return f"Informe trimestra - {self.id}"

    class Meta:
        verbose_name = u'Informe trimestral'
        verbose_name_plural = u'Informe trimestral'


class ListReports(models.Model):
    report = models.ForeignKey(
        TrimesterReports,
        on_delete=models.PROTECT
    )

    year = models.CharField(
        verbose_name=u'Año',
        max_length=4
    )

    trimester = models.CharField(
        verbose_name=u'Trimestre',
        choices=TRIMESTER_CHOICES,
        max_length=1,
        default='1'
    )

    title = models.TextField(
        verbose_name=u'Títutlo',
    )

    file_evolution = models.FileField(
        verbose_name=u'Evolución Tasas Limabor - Archivo',
        upload_to='reports/file',
        validators=[FileTypeValidator(
            allowed_types=['application/pdf', 'application/msword']
        )],
        help_text=u'los formatos permitidos son PDF',
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    def __str__(self):
        return f"{self.title}"

    class Meta:
        verbose_name = u'Listado Reportes'
        verbose_name_plural = u'Listado Reportes'
        ordering = ['my_order']


class BankingReports(AbstractSEO):
    text = RichTextUploadingYoutubeField(
        verbose_name=u'Texto',
        blank=True,
        null=True,
    )

    updated_date = models.DateField(
        verbose_name=u'Fecha de Actualización',
        auto_now_add=True,
    )

    def __str__(self):
        return f"Informe Bancario - {self.id}"

    class Meta:
        verbose_name = u'Informe Bancario'
        verbose_name_plural = u'Informe Bancario'


class ListBankingReports(AbstractSEO):
    banking_report = models.ForeignKey(
        BankingReports,
        on_delete=models.PROTECT
    )

    title = models.TextField(
        verbose_name=u'Título',
    )
    sub_title = models.TextField(
        verbose_name=u'Descripción Corta',
    )

    register_date = models.DateField(
        verbose_name=u'Fecha',
        default=datetime.now
    )

    type = models.CharField(
        verbose_name=u'Tipo Recurso',
        max_length=20,
        choices=TYPE_LIST_BANKING_REPORT,
        default=URL
    )

    url = models.URLField(
        verbose_name=u'URL',
        blank=True,
        null=True
    )

    file = models.FileField(
        verbose_name=u'Imagen/Video',
        upload_to='tips/file',
        blank=True,
        null=True,
        help_text='*Los formatos permitidos son JPG Y PNG (Imagenes) y MP4 (Videos). La imagen debe ser 1240px de ancho y la altura 630px, '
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
        default=TEMPLATE_6,
        choices=TEMPLATE_LIST_BANCKING_CHOICES
    )
    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    def __str__(self):
        return f"{str(self.id).zfill(4)} {self.title}"

    class Meta:
        verbose_name = u'Lista Informe Bancario'
        verbose_name_plural = u'ListaInforme Bancario'
        ordering = ['my_order']


class ContentTextFirstBankingReports(AbstractContentText):
    reports = models.ForeignKey(
        ListBankingReports,
        on_delete=models.CASCADE
    )


class ContentTitleTextFourthBankingReports(AbstractContentTitleText):
    reports = models.ForeignKey(
        ListBankingReports,
        on_delete=models.CASCADE
    )


class ContentTextSecondBankingReports(AbstractContentText):
    reports = models.ForeignKey(
        ListBankingReports,
        on_delete=models.CASCADE
    )


class ContentTextThirdBankingReports(AbstractContentText):
    reports = models.ForeignKey(
        ListBankingReports,
        on_delete=models.CASCADE
    )


class ContentTextFourthBankingReports(AbstractContentText):
    reports = models.ForeignKey(
        ListBankingReports,
        on_delete=models.CASCADE
    )


class ContentTextFifthBankingReports(AbstractContentText):
    reports = models.ForeignKey(
        ListBankingReports,
        on_delete=models.CASCADE
    )


class ContentTextSixthBankingReports(AbstractContentText):
    reports = models.ForeignKey(
        ListBankingReports,
        on_delete=models.CASCADE
    )


class ContentTextSeventhBankingReports(AbstractContentText):
    reports = models.ForeignKey(
        ListBankingReports,
        on_delete=models.CASCADE
    )


class ContentGalleryFirstBankingReports(AbstractContentGallery):
    reports = models.ForeignKey(
        ListBankingReports,
        on_delete=models.CASCADE
    )
    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentGallerySecondBankingReports(AbstractContentGallery):
    reports = models.ForeignKey(
        ListBankingReports,
        on_delete=models.CASCADE
    )
    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentGalleryThirdBankingReports(AbstractContentGallery):
    reports = models.ForeignKey(
        ListBankingReports,
        on_delete=models.CASCADE
    )
    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentGalleryFourthBankingReports(AbstractContentGallery):
    reports = models.ForeignKey(
        ListBankingReports,
        on_delete=models.CASCADE
    )
    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentGalleryFifthBankingReports(AbstractContentGallery):
    reports = models.ForeignKey(
        ListBankingReports,
        on_delete=models.CASCADE
    )

    title = models.CharField(
        verbose_name=u'Título',
        max_length=100
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']


class ContentImageBankingReports(AbstractContentImage):
    reports = models.ForeignKey(
        ListBankingReports,
        on_delete=models.CASCADE
    )


class ContentVideoBankingReports(AbstractContentVideo):
    reports = models.ForeignKey(
        ListBankingReports,
        on_delete=models.CASCADE
    )


class ContentTextImageFirstBankingReports(AbstractContentTextImage):
    reports = models.ForeignKey(
        ListBankingReports,
        on_delete=models.CASCADE
    )


class ContentTextImageSecondBankingReports(AbstractContentTextImage):
    reports = models.ForeignKey(
        ListBankingReports,
        on_delete=models.CASCADE
    )


class ContentTextVideoBankingReports(AbstractContentTextVideo):
    reports = models.ForeignKey(
        ListBankingReports,
        on_delete=models.CASCADE
    )


class ContentImageTextBankingReports(AbstractContentImageText):
    reports = models.ForeignKey(
        ListBankingReports,
        on_delete=models.CASCADE
    )


class ContentVideoTextBankingReports(AbstractContentVideoText):
    reports = models.ForeignKey(
        ListBankingReports,
        on_delete=models.CASCADE
    )
