from app.commons.models import (AbstractSEO, )
from django.core.validators import MinLengthValidator
from app.commons.constants import (TYPE_CMS, EVENT, STATE_CONTACT, REGISTERED, ORIGIN_CHOICES, COLOR_CHOICES, BLUE,
                                   WEBINAR, SPONSOR, CONTACT, ACTIVE)
from upload_validator import FileTypeValidator
from app.commons.fields import RichTextUploadingYoutubeField
from app.mediacontents.models import Event, Webinar
from app.commons.validators import ImageDimensionsValidator
from django.utils.safestring import mark_safe
from datetime import datetime
from django.db import models
from django.urls import reverse
from django.http import HttpResponse
from django.conf import settings

import os
import openpyxl
from openpyxl.writer.excel import save_virtual_workbook
from app.commons.constants import SOCIAL_CHOICES, FB


class Home(AbstractSEO):
    banking_report = models.ForeignKey(
        'stadisticts.ListBankingReports',
        verbose_name=u'Reciente informe bancario - #1',
        related_name='banking_report1',
        on_delete=models.SET_NULL,
        limit_choices_to={'is_active': ACTIVE},
        null=True
    )

    banking_report2 = models.ForeignKey(
        'stadisticts.ListBankingReports',
        verbose_name=u'Reciente informe bancario - #2',
        related_name='banking_report2',
        on_delete=models.SET_NULL,
        limit_choices_to={'is_active': ACTIVE},
        null=True,
        blank=True
    )

    banking_report3 = models.ForeignKey(
        'stadisticts.ListBankingReports',
        verbose_name=u'Reciente informe bancario - #3',
        related_name='banking_report3',
        on_delete=models.SET_NULL,
        limit_choices_to={'is_active': ACTIVE},
        null=True,
        blank=True,
        help_text='No colocar informe #3, sino ha colocado el informe #2'
    )

    news1 = models.ForeignKey(
        'mediacontents.New',
        verbose_name=u'Noticia - #1',
        related_name='news1',
        on_delete=models.SET_NULL,
        limit_choices_to={'is_active': ACTIVE},
        null=True,
        blank=False
    )

    news2 = models.ForeignKey(
        'mediacontents.New',
        verbose_name=u'Noticia - #2',
        related_name='news2',
        on_delete=models.SET_NULL,
        limit_choices_to={'is_active': ACTIVE},
        null=True,
        blank=True
    )

    news3 = models.ForeignKey(
        'mediacontents.New',
        verbose_name=u'Noticia - #3',
        related_name='news3',
        on_delete=models.SET_NULL,
        limit_choices_to={'is_active': ACTIVE},
        null=True,
        blank=True
    )

    label_events1 = models.CharField(
        max_length=100,
        verbose_name=u'Eventos - Título',
        default='Próximos',
        blank=True,
        help_text='En caso este campo esté vacío, se ocultará la sección de Eventos'
    )

    label_events2 = models.CharField(
        max_length=100,
        verbose_name=u'Eventos - Sub-título',
        default='EVENTOS Y WEBINARS',
        blank=True
    )

    type_one = models.CharField(
        verbose_name=u'Evento #01 - Tipo',
        max_length=10,
        choices=TYPE_CMS,
        default=EVENT,
        blank=True
    )

    event_document_one_event = models.CharField(
        max_length=5,
        verbose_name=u'Evento #01',
        blank=True
    )

    type_two = models.CharField(
        verbose_name=u'Evento #02 - Tipo',
        choices=TYPE_CMS,
        default=EVENT,
        max_length=10,
        blank=True
    )

    event_document_two_event = models.CharField(
        max_length=5,
        verbose_name=u'Evento #02',
        blank=True
    )

    def __str__(self):
        return f'Home {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Home'
        verbose_name_plural = u'Home'


class HomeBanner(models.Model):
    home = models.ForeignKey(
        Home,
        verbose_name=u'Home',
        on_delete=models.PROTECT
    )

    image_desktop = models.FileField(
        verbose_name=u'Imagen - Desktop',
        upload_to='home/image',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png'])
           #,ImageDimensionsValidator(width=1240, height=580)
        ],
        help_text='El ancho debe ser 1240px y la altura 580px, los formatos permitidos son JPG Y PNG',
        null =True,
        blank=False
    )

    image_mobile = models.FileField(
        verbose_name=u'Imagen - Mobile',
        upload_to='home/image',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png'])
        ],
        help_text='El ancho debe ser 400px y la altura 640px, los formatos permitidos son JPG Y PNG',
        null =True,
        blank=False
    )

    text_button = models.TextField(
        verbose_name=u'Texto Botón'
    )

    color_button = models.CharField(verbose_name=u'Color Botón', max_length=7, help_text="Código Color del botón", default='#FFFFFF')
    
    color_text_button = models.CharField(verbose_name=u'Color Texto Botón', max_length=7, help_text="Código Color del texto en el botón", default='#FFFFFF')


    url = models.URLField(
        verbose_name=u'URL'
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False
    )

    def __str__(self):
        return f'Listado de Banners {str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Listado de Banners'
        verbose_name_plural = u'Listado de Banners'
        ordering = ['my_order']


class Contact(models.Model):
    register_date = models.DateField(
        verbose_name=u'Fecha',
        default=datetime.now
    )

    origin = models.CharField(
        verbose_name=u'Fuente',
        max_length=10,
        choices=ORIGIN_CHOICES,
        default=EVENT
    )

    origin_id = models.IntegerField(
        verbose_name=u'ID Origen',
        default=0,
        null=True
    )

    title = models.TextField(
        verbose_name=u'Título',
    )

    motive = models.TextField(
        verbose_name=u'Motivo'
    )

    comment = models.TextField(
        verbose_name=u'Comentario'
    )

    state = models.CharField(
        verbose_name=u'Estado',
        choices=STATE_CONTACT,
        default=REGISTERED,
        max_length=15
    )

    note = models.TextField(
        verbose_name=u'Notas',
        null=True,
        blank=True
    )

    name = models.TextField(
        verbose_name=u'Nombres'
    )

    mobile = models.CharField(
        verbose_name=u'Teléfono',
        validators=[MinLengthValidator(9)],
        max_length=9
    )

    email = models.EmailField(
        verbose_name=u'Correo'
    )

    @property
    def code(self):
        return f'{str(self.id).zfill(4)}'

    @property
    def get_origin_html(self):
        try:
            if self.origin in [EVENT, SPONSOR]:
                title = Event.objects.get(id=self.origin_id).title
                url = reverse('admin:mediacontents_event_change', args=(self.origin_id,))
                value = mark_safe(f'<div class ="readonly" ><a style="color:#447e9b !important" href="{url}" target="_blank">{title}</a></div>')
            elif self.origin == WEBINAR:
                title = Webinar.objects.get(id=self.origin_id).title
                url = reverse('admin:mediacontents_webinar_change', args=(self.origin_id,))
                value = mark_safe(f'<div class ="readonly" ><a style="color:#447e9b !important" href="{url}" target="_blank">{title}</a></div>')
            else:
                value = mark_safe(f'<div class ="readonly" ><a style="color:#447e9b !important" href="" target="_blank">Contacto</a></div>')
        except Exception as e:
            value = mark_safe(f'<div class ="readonly" ><p>-</p></div>')
        return value

    @property
    def get_origin_hyperlink(self):
        try:
            if self.origin in [EVENT, SPONSOR]:
                title = Event.objects.get(id=self.origin_id).title
                value = f"{settings.BASE_URL}{reverse('admin:mediacontents_event_change', args=(self.origin_id,))}"
            elif self.origin == WEBINAR:
                title = Webinar.objects.get(id=self.origin_id).title
                value = f"{settings.BASE_URL}{reverse('admin:mediacontents_webinar_change', args=(self.origin_id,))}"
            else:
                title = 'Contacto'
                value = 'Contacto'
        except Exception as e:
            value = '-'
            title = '-'
        return '=HYPERLINK("{}", "{}")'.format(value, title)

    def __str__(self):
        return f'{str(self.id).zfill(4)}'

    @staticmethod
    def generate_report(contacts):
        route = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

        file = f'{route}/static/file/contact_template.xlsx'
        workbook = openpyxl.load_workbook(filename=file)
        worksheet = workbook.active

        row = 3
        for classification in contacts:
            cell = worksheet.cell(row=row, column=1)
            cell.value = classification.code

            cell = worksheet.cell(row=row, column=2)
            cell.value = classification.register_date.strftime("%d/%m/%Y")

            cell = worksheet.cell(row=row, column=3)
            cell.value = classification.get_origin_display()

            cell = worksheet.cell(row=row, column=4)
            cell.value = classification.get_origin_hyperlink

            cell = worksheet.cell(row=row, column=5)
            cell.value = classification.title

            cell = worksheet.cell(row=row, column=6)
            cell.value = classification.motive

            cell = worksheet.cell(row=row, column=7)
            cell.value = classification.comment

            cell = worksheet.cell(row=row, column=12)
            cell.value = classification.get_state_display()

            cell = worksheet.cell(row=row, column=8)
            cell.value = classification.note

            cell = worksheet.cell(row=row, column=9)
            cell.value = classification.name

            cell = worksheet.cell(row=row, column=10)
            cell.value = classification.mobile

            cell = worksheet.cell(row=row, column=11)
            cell.value = classification.email

            row += 1

        workbook.close()
        response = HttpResponse(content=save_virtual_workbook(workbook),
                                content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
        response['Content-Disposition'] = 'attachment; filename="solicitud-de-contactos.xlsx"'

        return response

    class Meta:
        verbose_name = u'Solicitudes de Contacto'
        verbose_name_plural = u'Solicitudes de Contacto'


class OtherPages(models.Model):
    cookie_message = models.TextField(
        verbose_name=u'Mensaje Cookie del Sitio'
    )

    wsp_number = models.TextField(
        verbose_name=u'Vínculo'
    )
    
    show_wsp_number = models.BooleanField(
        verbose_name=u'Mostrar chat whatsapp', default=True,
    )

    contact_email = models.EmailField(
        verbose_name=u'Email'
    )

    contact_address = models.TextField(
        verbose_name=u'Dirección'
    )

    contact_mobile = models.CharField(
        verbose_name=u'Teléfono',
        validators=[MinLengthValidator(9)],
        max_length=15
    )

    glossary_title = models.TextField(
        verbose_name=u'Título'
    )

    tagging_first = models.TextField(
        verbose_name=u'Categorías'
    )

    re_title = models.TextField(
        verbose_name=u'Título'
    )

    re_description = models.TextField(
        verbose_name=u'Descripción'
    )

    faq_title = models.TextField(
        verbose_name=u'Título'
    )

    tagging = models.TextField(
        verbose_name=u'Grupos'
    )

    def __str__(self):
        return f'{str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Otras páginas'
        verbose_name_plural = u'Otras páginas'


class OtherPagesReclamations(models.Model):
    other_page = models.ForeignKey(
        OtherPages,
        on_delete=u'Otras Paginas'
    )

    description = RichTextUploadingYoutubeField(
        verbose_name=u'Descripción Reclamo'
    )

    indications = RichTextUploadingYoutubeField(
        verbose_name=u'Indicaciones documentos adjuntos'
    )

    footer_page = RichTextUploadingYoutubeField(
        verbose_name=u'Pie de página'
    )

    claim_text = RichTextUploadingYoutubeField(
        verbose_name=u'Texto - Reclamo ingresado'
    )

    complaint_text = RichTextUploadingYoutubeField(
        verbose_name=u'Texto - Queja ingresada'
    )

    email = models.EmailField(
        verbose_name=u'Email ASBANC'
    )

    def __str__(self):
        return f'{str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Libro de Reclamaciones'
        verbose_name_plural = u'Libro de Reclamaciones'


class OtherPagesReclamationsService(models.Model):
    other_reclamations = models.ForeignKey(
        OtherPagesReclamations,
        on_delete=models.PROTECT
    )

    name = models.TextField(
        verbose_name=u'Nombre'
    )

    def __str__(self):
        return f'{str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Listado de Servicios'
        verbose_name_plural = u'Listado de Servicios'


class OtherPagesReclamationsServiceDetail(models.Model):
    other_reclamations_service = models.ForeignKey(
        OtherPagesReclamationsService,
        on_delete=models.PROTECT
    )

    name = models.TextField(
        verbose_name=u'Nombre'
    )

    def __str__(self):
        return f'{str(self.id).zfill(4)}'

    class Meta:
        verbose_name = u'Listado de Servicios Detalle'
        verbose_name_plural = u'Listado de Servicios Detalle'


class GlossaryCategory(models.Model):
    name = models.TextField(
        verbose_name=u'Nombre'
    )

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categoria'


class Glossary(models.Model):
    term = models.TextField(
        verbose_name=u'Termino'
    )

    meaning = RichTextUploadingYoutubeField(
        verbose_name=u'Significado'
    )

    category = models.ForeignKey(
        GlossaryCategory,
        verbose_name=u'Categoría',
        on_delete=models.PROTECT
    )

    def __str__(self):
        return f'{self.term}'

    class Meta:
        verbose_name = u'Termino'
        verbose_name_plural = u'Termino'


class GlossaryStartWith(models.Model):
    char = models.CharField(
        verbose_name=u'Letra',
        max_length=1
    )

    # created_at = models.DateField(
    #     verbose_name=u'Creado'
    # )


class Faq(models.Model):
    name = models.TextField(
        verbose_name=u'Título'
    )

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = u'Preguntas Frecuentes'
        verbose_name_plural = u'Preguntas Frecuentes'


class FaqGroup(models.Model):
    name = models.TextField(
        verbose_name='Nombre'
    )

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = 'Grupo'
        verbose_name_plural = 'Grupo'


class Question(models.Model):
    faq = models.ForeignKey(
        Faq,
        on_delete=models.PROTECT
    )

    question = models.TextField(
        verbose_name=u'Pregunta'
    )

    answer = RichTextUploadingYoutubeField(
        verbose_name=u'Respuesta'
    )

    group = models.ForeignKey(
        FaqGroup,
        verbose_name=u'Grupo',
        on_delete=models.PROTECT
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    def __str__(self):
        return f'{self.question}'

    class Meta:
        verbose_name = u'Preguntas Frecuentes'
        verbose_name_plural = u'Preguntas Frecuentes'
        ordering = ('my_order',)


class PrivatePolicy(models.Model):
    name = models.TextField(
        verbose_name=u'Título'
    )

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = u'Politicas de Privacidad'
        verbose_name_plural = u'Politicas de Privacidad'


class Policy(models.Model):
    private_policy = models.ForeignKey(
        PrivatePolicy,
        on_delete=models.PROTECT
    )

    name = models.TextField(
        verbose_name=u'Título'
    )

    content = RichTextUploadingYoutubeField(
        verbose_name=u'Contenido'
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = u'Politicas de Privacidad'
        verbose_name_plural = u'Politicas de Privacidad'
        ordering = ('my_order',)


class TermConditions(models.Model):
    name = models.TextField(
        verbose_name=u'Título'
    )

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = u'Terminos y Condiciones'
        verbose_name_plural = u'Terminos y Condiciones'


class Term(models.Model):
    term_condition = models.ForeignKey(
        TermConditions,
        on_delete=models.PROTECT
    )

    name = models.TextField(
        verbose_name=u'Título'
    )

    content = RichTextUploadingYoutubeField(
        verbose_name=u'Contenido'
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = u'Terminos y Condiciones'
        verbose_name_plural = u'Terminos y Condiciones'
        ordering = ('my_order',)


class RateSimulations(models.Model):
    name = models.TextField(
        verbose_name=u'Banco'
    )

    def __str__(self):
        return f'{self.name}'

    class Meta:
        verbose_name = u'Simuladores de Tasas'
        verbose_name_plural = u'Simuladores de Tasas'


class Simulations(models.Model):
    rate = models.ForeignKey(
        RateSimulations,
        on_delete=models.PROTECT,
    )

    name = models.TextField(
        verbose_name=u'Nombre'
    )

    link = models.URLField(
        verbose_name=u'Link'
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    class Meta:
        ordering = ['my_order']
        verbose_name = u'Listado de simuladores'
        verbose_name_plural = u'Listado de simuladores'


class HeaderFooter(models.Model):
    header_logo = models.FileField(
        verbose_name=u'Logo Header',
        upload_to='header_footer/header',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png']),
            ImageDimensionsValidator(width=244, height=67)
        ],
        help_text='El ancho debe ser 244px y la altura 67px, los formatos permitidos son JPG Y PNG'
    )

    footer_logo = models.FileField(
        verbose_name=u'Logo Footer',
        upload_to='header_footer/header',
        validators=[
            FileTypeValidator(allowed_types=['image/jpeg', 'image/png']),
            ImageDimensionsValidator(width=244, height=67)
        ],
        help_text='El ancho debe ser 244px y la altura 67px, los formatos permitidos son JPG Y PNG'
    )

    footer_column_one = models.TextField(
        verbose_name=u'Footer - Título Columna #1'
    )

    footer_column_two = models.TextField(
        verbose_name=u'Footer - Título Columna #2'
    )

    footer_column_three = models.TextField(
        verbose_name=u'Footer - Título Columna #3'
    )

    footer_line_one = models.TextField(
        verbose_name=u'Footer - Liston Inferior #1'
    )

    footer_line_two = models.TextField(
        verbose_name=u'Footer - Liston Inferior #2'
    )

    footer_line_three = models.TextField(
        verbose_name=u'Footer - Liston Inferior #3'
    )

    def __str__(self):
        return f'Header Footer {self.id}'

    class Meta:
        verbose_name = u'Header Footer'
        verbose_name_plural = u'Header Footer'


class BaseHeaderFooterInternal(models.Model):
    COLUMN_1 = 'COLUMN_1'
    COLUMN_2 = 'COLUMN_2'

    COLUMN_CHOICES = (
        (COLUMN_1, 'Fila Uno'),
        (COLUMN_2, 'Fila Dos')
    )

    name = models.TextField(
        verbose_name=u'Etiqueta'
    )

    link = models.TextField(
        verbose_name=u'Link'
    )

    column = models.CharField(
        verbose_name=u'Fila',
        max_length=20,
        choices=COLUMN_CHOICES,
        default=COLUMN_1
    )


class FooterInternal(BaseHeaderFooterInternal):
    header_footer = models.ForeignKey(
        HeaderFooter,
        on_delete=models.PROTECT
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    def __str__(self):
        return f'Footer {self.id}'

    class Meta:
        ordering = ['my_order']
        verbose_name = u'Listado de simuladores'
        verbose_name_plural = u'Listado de simuladores'


class HeaderInternal(BaseHeaderFooterInternal):
    header_footer = models.ForeignKey(
        HeaderFooter,
        on_delete=models.PROTECT
    )

    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    def __str__(self):
        return f'Header {self.id}'

    class Meta:
        ordering = ['my_order']
        verbose_name = u'Listado de simuladores'
        verbose_name_plural = u'Listado de simuladores'


class SocialNetwork(models.Model):
    header_footer = models.ForeignKey(
        HeaderFooter,
        on_delete=models.PROTECT
    )

    option = models.CharField(
        verbose_name=u'Red',
        choices=SOCIAL_CHOICES,
        max_length=2,
        default=FB
    )

    link = models.URLField(
        verbose_name=u'Link'
    )

    logo = models.FileField(
        verbose_name=u'Logo',
        upload_to='home/image',
        validators=[
            FileTypeValidator(allowed_types=['image/svg', 'image/png']),
        ],
        null=True,
        blank=False,
        help_text='El ancho y alto debe ser 24px. los formatos permitidos son SVG Y PNG'
    )


    my_order = models.PositiveIntegerField(
        verbose_name=u'Orden',
        default=0, blank=False, null=False)

    def __str__(self):
        return f'Red Social {self.id}'

    class Meta:
        ordering = ['my_order']
        verbose_name = u'Red Social'
        verbose_name_plural = u'Red Social'


class SocialNetworkIcons(models.Model):
    option = models.CharField(
        verbose_name=u'Red',
        choices=SOCIAL_CHOICES,
        max_length=2,
        default=FB, 
        unique=True
    )

    logo = models.FileField(
        verbose_name=u'Logo',
        upload_to='home/image',
        validators=[
            FileTypeValidator(allowed_types=['image/svg', 'image/png']),
        ],
        null=True,
        blank=False,
        help_text='El ancho y alto debe ser 24px. los formatos permitidos son SVG Y PNG'
    )

    estadisticas_sector = models.BooleanField('Estadísticas del Sector', default=False)
    usuarios = models.BooleanField('Usuarios', default=False)
    educacion_financiera = models.BooleanField('Educación Financiera', default=False)
    servicios_asbanc = models.BooleanField('Servicios Asbanc', default=False)
    prensa = models.BooleanField('Prensa', default=False)
    eventos = models.BooleanField('Eventos', default=False)

    def __str__(self):
        return f'Red Social {self.option}'

    class Meta:
        ordering = ['option']
        verbose_name = u'Íconos - Redes Sociales'
        verbose_name_plural = u'Íconos - Redes Sociales'


