from django.contrib import admin
from app.commons.admin import ModelBaseAdmin, InlineBaseStackedInlineWithOutOrder
from .models import Email, ComplaintBook, SEO, ComplaintBookFile, Gallery
from .forms import SEOForm, ComplaintBookFileForm
from django.utils.safestring import mark_safe


@admin.register(Gallery)
class GalleryAdmin(ModelBaseAdmin):
    list_display = ('id', 'name', 'image')
    search_fields = ('name',)


@admin.register(SEO)
class SEOAdmin(ModelBaseAdmin):
    list_display = ('seo_title', 'seo_description', 'seo_keyword', 'origin')
    form = SEOForm
    exclude = ('seo_url',)

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        extra_context = {'title': 'SEO'}
        return super(SEOAdmin, self).changelist_view(request, extra_context=extra_context)

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = 'Información SEO'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def add_view(self, request, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = 'Añadir SEO'
        return super().add_view(
            request, form_url='', extra_context=extra_context
        )


class ComplaintBookFileInline(InlineBaseStackedInlineWithOutOrder):
    model = ComplaintBookFile
    form = ComplaintBookFileForm
    verbose_name = 'Archivos'
    verbose_name_plural = 'Archivos'
    readonly_fields = ('file',)

    def has_add_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(ComplaintBook)
class ComplaintBookAdmin(ModelBaseAdmin):
    list_display = ('get_code',
                    'document_type', 'document_number', 'name', 'first_last_name', 'second_last_name', 'is_adult',
                    'is_claim',
                    'is_complaint', 'get_created_at'
                    )
    search_fields = (
        'id', 'document_number', 'name', 'first_last_name', 'second_last_name', 'representative_document_number',
        'representative_name', 'representative_first_last_name', 'representative_second_last_name')
    fieldsets = [
        ('Datos Personales',
         {'fields': ['is_adult', 'document_type', 'document_number', 'name', 'first_last_name', 'second_last_name']}),
        ('Datos del Apoderado', {
            'fields': ['representative_document_type', 'representative_document_number', 'representative_name',
                       'representative_first_last_name', 'representative_second_last_name']}),
        ('Representa a una empresa', {'fields': ['is_a_business', 'ruc', 'business_name']}),
        ('Datos del Contacto', {'fields': ['email', 'phone', 'mobile', 'mobile_type', 'address', 'reference']}),
        ('Donde le enviamos la carta de respuesta?', {'fields': [('send_to_email', 'send_to_card'), ]}),
        ('Detalle del Reclamo', {'fields': [('service', 'is_claim', 'is_complaint'), 'detail']}),
    ]

    inlines = [ComplaintBookFileInline]

    readonly_fields = ('is_adult', 'document_type', 'document_number', 'name', 'first_last_name', 'second_last_name',
                       'representative_document_type', 'representative_document_number', 'representative_name',
                       'representative_first_last_name', 'representative_second_last_name', 'is_a_business', 'ruc',
                       'business_name', 'email', 'phone', 'mobile', 'mobile_type', 'address', 'reference',
                       'send_to_email', 'send_to_card', 'service', 'is_claim', 'is_complaint',
                       'detail'
                       )

    def get_code(self, obj):
        return obj.id

    get_code.short_description = 'Código'

    def get_created_at(self, obj):
        return obj.created_at.strftime("%d/%m/%Y, %H:%M:%S")

    get_created_at.short_description = u'Fecha de Creación'

    def has_delete_permission(self, request, obj=None):
        return False

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    class Media:
        js = ('js/complaint_book.js',)


@admin.register(Email)
class EmailAdmin(admin.ModelAdmin):
    search_fields = ('email_to',)
    list_display = ('id', 'email_to',
                    'get_type', 'get_created_at',)
    # readonly_fields = ('get_identification_url', )
    list_filter = ('type',)

    # def get_fieldsets(self, request, obj=None):
    #     fieldsets = create_fieldset(None, ('document_number', 'email_to', 'data',
    #                                        'subject', 'template', 'attachments', 'get_type'))
    #     field_tests = [(obj.type == Email.IDENTIFICATION, 'get_identification_url')]
    #     return [add_field_to_fieldset(fieldsets, field_tests)]

    def get_created_at(self, obj):
        return obj.created_at.strftime("%d/%m/%Y, %H:%M:%S")

    get_created_at.short_description = u'Fecha de Creación'

    def changelist_view(self, request, extra_context=None):
        extra_context = {'title': 'Listado de Emails'}
        return super(EmailAdmin, self).changelist_view(request, extra_context=extra_context)

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    def get_type(self, obj):
        return obj.get_type_display()

    get_type.short_description = u'Tipo'

    # def get_identification_url(self, obj):
    #     if obj.type == Email.IDENTIFICATION:
    #         if obj.data and isinstance(obj.data, str):
    #             data = json.loads(obj.data)
    #             uuid = data.get('uuid')
    #             url = f'{settings.FRONTEND_BASE_URL}/clientes/{uuid}/cuenta/'
    #             return mark_safe(f'<a href="{url}" target="_blank">{url}</a>')
    #     return '-'
    # get_identification_url.short_description = u'URL de Validación'
