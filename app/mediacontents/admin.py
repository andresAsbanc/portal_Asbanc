from app.commons.admin import (ModelBaseAdmin, InlineBaseStackedInlineWithOutOrder, InlineBaseStackedInlineOrder,
                               InlineBaseTabularInlineOrder, InlineBaseTabularInlineWithOutOrder)
from .models import (Theme, EventWebinar, Webinar, WebinarBanner, WebinarDetail, WebinarSponsors, WebinarSpeakers,
                     WebinarRegister, WebinarFAQ, WebinarContact, MediaContent, MediaContentJournalist,
                     MediaContentJournalistSpokesman, MediaContentJournalistPhoto, MediaContentJournalistVideo,
                     MediaContentContact, ContentTextFirstNew, ContentTextSecondNew,
                     ContentGalleryFirstNew, ContentGallerySecondNew, ContentTextThirdNew,
                     ContentTextFourthNew, ContentImageNew, ContentVideoNew, ContentTextImageFirstNew,
                     ContentTextImageSecondNew, ContentImageTextNew, ContentGalleryThirdNew,
                     ContentGalleryFourthNew, ContentTextFifthNew, ContentGalleryFifthNew,
                     ContentTextSixthNew, ContentTextSeventhNew, ContentMediaFirstNew, New, Event, EventBanner,
                     EventInformation, EventProgram, EventProgramDay, EventProgramDaySchedule,
                     EventProgramDayScheduleDetail, EventInscription, EventInscriptionTariff,
                     EventSponsors, EventSponsorsDetail, EventSponsorsList, EventContact, EventRegister,
                     EventRegisterCustomers, WebinarRegisterTaggingFirst, WebinarRegisterTaggingSecond,
                     WebinarDetailTagging, EventInformationTagging, EventInformationTaggingFirst,
                     EventInformationTaggingSecond)
from django.contrib import admin
from django.shortcuts import redirect
from django.urls import reverse
from .forms import (ThemeForms, WebinarForm, WebinarFAQForm, WebinarRegisterForm, WebinarDetailForm,
                    MediaContentJournalistPhotoForm, MediaContentJournalistVideoForm, MediaContentContactForm,
                    MediaContentJournalistSpokesmanForm, NewForm, EventRegisterForm, EventInformationForm,
                    EventProgramDayScheduleForm, EventForm, MediaContentForm)
from app.commons.filters_admin import (IsActiveChoiceFieldFilter, ThemeMediaContentFilter, StateFilter, EventFilter,
                                       ThemeEventMediaContentFilter)
from django.conf import settings
from app.commons.constants import TEMPLATE_LIST_NEW, ACTIVE

from django import forms
from app.commons.supports import get_fields_textarea

from django.urls import reverse, path
from django.db.models import Q

import nested_admin


@admin.register(EventInformationTaggingSecond)
class EventInformationTaggingSecondAdmin(ModelBaseAdmin):
    def get_model_perms(self, request):
        return {}

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(EventInformationTaggingFirst)
class EventInformationTaggingFirstAdmin(ModelBaseAdmin):
    def get_model_perms(self, request):
        return {}

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(EventInformationTagging)
class EventInformationTaggingAdmin(ModelBaseAdmin):
    def get_model_perms(self, request):
        return {}

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(WebinarRegisterTaggingSecond)
class WebinarRegisterTaggingSecondAdmin(ModelBaseAdmin):
    def get_model_perms(self, request):
        return {}

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(WebinarRegisterTaggingFirst)
class WebinarRegisterTaggingFirstAdmin(ModelBaseAdmin):
    def get_model_perms(self, request):
        return {}

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(WebinarDetailTagging)
class WebinarDetailTaggingAdmin(ModelBaseAdmin):
    def get_model_perms(self, request):
        return {}

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


class EventRegisterCustomersInline(InlineBaseTabularInlineWithOutOrder):
    model = EventRegisterCustomers
    verbose_name = 'Listado de Participantes'
    verbose_name_plural = 'Listado de Participantes'
    min_num = 1
    extra = 0
    readonly_fields = ('tariff', 'name', 'last_name', 'gender', 'document_number',
                       'business_name', 'place', 'address', 'district', 'province',
                       'country', 'phone', 'annexed', 'mobile', 'main_email')

    def has_add_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(EventRegister)
class EventRegisterAdmin(admin.ModelAdmin):
    list_display = ('get_code', 'name', 'get_register_date', 'get_event', 'business_name', 'get_quantity', 'get_state')
    search_fields = ('name', 'business_name')
    fieldsets = [
        (None, {'fields': ['code', 'register_date', 'event']}),
        ('Información de Pagos',
         {'fields': ['name', 'phone', 'annexed', 'mobile', 'main_email', 'secondary_email', 'business_name', 'ruc',
                     'address', 'note', 'state']}),
        ('Como te enteraste del Evento?',
         {'fields': [('facebook', 'linkedin', 'twitter', 'web', 'other'), ]}
         ),
    ]

    readonly_fields = (
        'register_date', 'event', 'name', 'phone', 'annexed', 'mobile', 'main_email', 'secondary_email',
        'business_name', 'ruc', 'address', 'facebook', 'linkedin', 'twitter', 'web', 'other')

    list_filter = (EventFilter, StateFilter,)
    form = EventRegisterForm
    inlines = [EventRegisterCustomersInline]

    def get_urls(self):
        urls = super(EventRegisterAdmin, self).get_urls()
        custom_urls = [
            path('emit/', self.admin_site.admin_view(self.report_service),
                 name='report-export-event-register'),
        ]

        return custom_urls + urls

    def report_service(self, request, *args, **kwargs):
        qfilter = Q(id__isnull=False)
        status = request.GET.get('status')
        event = request.GET.get('event')

        if status:
            qfilter.add(Q(state=status, ), qfilter.connector)
        if event:
            qfilter.add(Q(event=event, ), qfilter.connector)

        event_registers = EventRegister.objects.filter(qfilter).order_by('-id')
        return EventRegister.generate_report(event_registers)

    def changelist_view(self, request, extra_context=None):
        extra_context = {'title': f'Solicitudes de Inscripción al Evento'}
        return super(EventRegisterAdmin, self).changelist_view(request, extra_context=extra_context)

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = 'Solicitudes de Inscripción al Evento'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def has_delete_permission(self, request, obj=None):
        return False

    def has_add_permission(self, request):
        return False

    def get_code(self, obj):
        return f'{str(obj.id).zfill(4)}'

    get_code.short_description = u'Código'

    def get_register_date(self, obj):
        return obj.register_date.strftime("%d/%m/%Y")

    get_register_date.short_description = u'Fecha de Registro'
    get_register_date.admin_order_field = 'register_date'

    def get_event(self, obj):
        return obj.event.title if obj.event else '-'

    get_event.short_description = u'Evento'

    def get_quantity(self, obj):
        return len(obj.eventregistercustomers_set.all()) if obj.eventregistercustomers_set.exists() else 0

    get_quantity.short_description = u'# Personas'

    def get_state(self, obj):
        return obj.get_state_display()

    get_state.short_description = u'Estado'


class EventContactInline(nested_admin.NestedStackedInline):
    model = EventContact
    verbose_name = 'Contacto'
    verbose_name_plural = 'Contacto'
    min_num = 1
    extra = 0
    max_num = 1

    def formfield_for_dbfield(self, db_field, **kwargs):
        formfield = super(EventContactInline, self).formfield_for_dbfield(db_field, **kwargs)

        display_as_textfields = get_fields_textarea(self.model)

        if db_field.name in display_as_textfields:
            formfield.widget = forms.TextInput()
        return formfield


class EventSponsorsListInline(nested_admin.NestedTabularInline):
    model = EventSponsorsList
    verbose_name = 'Listado de Auspiciadores ↑ ↓'
    verbose_name_plural = 'Listado de Auspiciadores ↑ ↓'
    fields = ('my_order', 'name', 'category', 'url', 'text', 'image')
    min_num = 1
    extra = 0
    sortable_field_name = "my_order"

    def formfield_for_dbfield(self, db_field, **kwargs):
        formfield = super(EventSponsorsListInline, self).formfield_for_dbfield(db_field, **kwargs)

        display_as_textfields = get_fields_textarea(self.model)

        if db_field.name in display_as_textfields:
            formfield.widget = forms.TextInput()
        return formfield


class EventSponsorsDetailInline(nested_admin.NestedTabularInline):
    model = EventSponsorsDetail
    verbose_name = 'Listado Detalle de Categorías Auspiciador ↑ ↓'
    verbose_name_plural = 'Listado Detalle de Categorías Auspiciador ↑ ↓'
    fields = ('my_order', 'about', 'category_one', 'category_two', 'category_three', 'category_four')
    min_num = 1
    extra = 0
    sortable_field_name = "my_order"

    def formfield_for_dbfield(self, db_field, **kwargs):
        formfield = super(EventSponsorsDetailInline, self).formfield_for_dbfield(db_field, **kwargs)

        display_as_textfields = get_fields_textarea(self.model)

        if db_field.name in display_as_textfields:
            formfield.widget = forms.TextInput()
        return formfield


class EventSponsorsInline(nested_admin.NestedStackedInline):
    model = EventSponsors
    verbose_name = 'Auspiciadores'
    verbose_name_plural = 'Auspiciadores'
    min_num = 1
    extra = 0
    max_num = 1
    inlines = [EventSponsorsDetailInline, EventSponsorsListInline]

    def formfield_for_dbfield(self, db_field, **kwargs):
        formfield = super(EventSponsorsInline, self).formfield_for_dbfield(db_field, **kwargs)

        display_as_textfields = get_fields_textarea(self.model)

        if db_field.name in display_as_textfields:
            formfield.widget = forms.TextInput()
        return formfield


class EventInscriptionTariffInline(nested_admin.NestedTabularInline):
    model = EventInscriptionTariff
    verbose_name = u'Tarifario ↑ ↓'
    verbose_name_plural = u'Tarifario ↑ ↓'
    fields = ('my_order', 'tariff', 'individual', 'comparative')
    min_num = 1
    extra = 0
    sortable_field_name = "my_order"

    def formfield_for_dbfield(self, db_field, **kwargs):
        formfield = super(EventInscriptionTariffInline, self).formfield_for_dbfield(db_field, **kwargs)

        display_as_textfields = get_fields_textarea(self.model)

        if db_field.name in display_as_textfields:
            formfield.widget = forms.TextInput()
        return formfield


class EventInscriptionInline(nested_admin.NestedTabularInline):
    model = EventInscription
    verbose_name = u'Inscribete'
    verbose_name_plural = u'Inscribete'
    min_num = 1
    max_num = 1
    extra = 0
    inlines = [EventInscriptionTariffInline]

    def formfield_for_dbfield(self, db_field, **kwargs):
        formfield = super(EventInscriptionInline, self).formfield_for_dbfield(db_field, **kwargs)

        display_as_textfields = get_fields_textarea(self.model)

        if db_field.name in display_as_textfields:
            formfield.widget = forms.TextInput()
        return formfield


class EventProgramDayScheduleDetailInline(nested_admin.NestedTabularInline):
    model = EventProgramDayScheduleDetail
    verbose_name = u'Listado Detalle del Horario ↑ ↓'
    verbose_name_plural = u'Listado Detalle del Horario ↑ ↓'
    fields = ('my_order', 'text', 'image', 'icon', 'linkedin')
    min_num = 1
    extra = 0
    sortable_field_name = "my_order"

    def formfield_for_dbfield(self, db_field, **kwargs):
        formfield = super(EventProgramDayScheduleDetailInline, self).formfield_for_dbfield(db_field, **kwargs)

        display_as_textfields = get_fields_textarea(self.model)

        if db_field.name in display_as_textfields:
            formfield.widget = forms.TextInput()
        return formfield


class EventProgramDayScheduleInline(nested_admin.NestedTabularInline):
    model = EventProgramDaySchedule
    form = EventProgramDayScheduleForm
    fields = ('my_order', 'code', 'schedule')
    # readonly_fields = ('my_order',)
    verbose_name = u'Listado de Horario ↑ ↓'
    verbose_name_plural = u'Listado de Horario ↑ ↓'
    min_num = 1
    extra = 0
    sortable_field_name = "my_order"
    inlines = [EventProgramDayScheduleDetailInline]

    def formfield_for_dbfield(self, db_field, **kwargs):
        formfield = super(EventProgramDayScheduleInline, self).formfield_for_dbfield(db_field, **kwargs)

        display_as_textfields = get_fields_textarea(self.model)

        if db_field.name in display_as_textfields:
            formfield.widget = forms.TextInput()
        return formfield


class EventProgramDayInline(nested_admin.NestedTabularInline):
    model = EventProgramDay
    verbose_name = u'Dia ↑ ↓'
    verbose_name_plural = u'Dia ↑ ↓'
    min_num = 1
    extra = 0
    fields = ('register_date', 'text')
    inlines = [EventProgramDayScheduleInline]

    def formfield_for_dbfield(self, db_field, **kwargs):
        formfield = super(EventProgramDayInline, self).formfield_for_dbfield(db_field, **kwargs)

        display_as_textfields = get_fields_textarea(self.model)

        if db_field.name in display_as_textfields:
            formfield.widget = forms.TextInput()
        return formfield


class EventProgramInline(nested_admin.NestedStackedInline):
    model = EventProgram
    verbose_name = u'Programas'
    verbose_name_plural = u'Programas'
    min_num = 1
    max_num = 1
    extra = 0
    inlines = [EventProgramDayInline]

    def formfield_for_dbfield(self, db_field, **kwargs):
        formfield = super(EventProgramInline, self).formfield_for_dbfield(db_field, **kwargs)

        display_as_textfields = get_fields_textarea(self.model)

        if db_field.name in display_as_textfields:
            formfield.widget = forms.TextInput()
        return formfield


class EventInformationInline(nested_admin.NestedStackedInline):
    model = EventInformation
    form = EventInformationForm
    fields = ('description', 'tagging', 'tagging_input', 'benefit', 'image_benefit', 'tagging_benefit',
              'tagging_first_input', 'structure', 'image_structure', 'tagging_structure', 'tagging_second_input',
              )
    verbose_name = u'Información'
    verbose_name_plural = u'Información'
    min_num = 1
    max_num = 1
    extra = 0

    # sortable_field_name = "id"

    def formfield_for_dbfield(self, db_field, **kwargs):
        formfield = super(EventInformationInline, self).formfield_for_dbfield(db_field, **kwargs)

        display_as_textfields = get_fields_textarea(self.model)

        if db_field.name in display_as_textfields:
            formfield.widget = forms.TextInput()
        return formfield


class EventBannerInline(nested_admin.NestedStackedInline):
    model = EventBanner
    verbose_name = u'Banner'
    verbose_name_plural = u'Banner'
    min_num = 1
    max_num = 1
    extra = 0
    # sortable_field_name = "id"


@admin.register(Event)
class EventAdmin(ModelBaseAdmin, nested_admin.NestedModelAdmin):
    list_display = ('get_code', 'title', 'get_register_date', 'theme', 'get_is_active')
    search_fields = ('id', 'title')
    form = EventForm
    list_filter = (IsActiveChoiceFieldFilter, ThemeEventMediaContentFilter)

    inlines = [EventBannerInline, EventInformationInline, EventProgramInline, EventInscriptionInline,
               EventSponsorsInline, EventContactInline]

    def get_is_active(self, obj):
        return 'Activado' if obj.is_active == ACTIVE else 'Desactivado'

    get_is_active.short_description = u'Estado'
    get_is_active.admin_order_field = 'is_active'

    def get_register_date(self, obj):
        return obj.register_date_internal

    get_register_date.short_description = u'Fecha de Registro'
    get_register_date.admin_order_field = 'register_date'

    def get_code(self, obj):
        return f'{str(obj.id).zfill(4)}'

    get_code.short_description = u'Código'
    get_code.admin_order_field = 'id'

    class Media:
        css = {
            "all": (
                'css/vendor/sweetalert2.min.css', 'css/media_contents.css', 'css/inlines.css',
                'css/vendor/jquery.tagsinput.css'
            )
        }
        js = (
            'js/vendor/sweetalert2.min.js', 'js/media_contents.js', 'js/media_contents_event.js',
            'js/vendor/jquery.tagsinput.js',
            'js/event.js',
            # 'js/vendor/ckeditor_overdrive.js',
        )


class ContentImageTextInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentImageTextNew
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Imagen y Texto'
    verbose_name_plural = u'Segemento Imagen y Texto'


class ContentTextImageFirstInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextImageFirstNew
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto y Imagen'
    verbose_name_plural = u'Segemento Texto y Imagen'


class ContentTextImageSecondInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextImageSecondNew
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto y Imagen'
    verbose_name_plural = u'Segemento Texto y Imagen'


class ContentVideoInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentVideoNew
    min_num = 0
    extra = 0
    verbose_name = u'Segemento Solo Video'
    verbose_name_plural = u'Segemento Solo Video'


class ContentImageInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentImageNew
    min_num = 0
    extra = 0
    verbose_name = u'Segemento Solo Imagen'
    verbose_name_plural = u'Segemento Solo Imagen'


class ContentGalleryFirstInline(InlineBaseStackedInlineOrder):
    model = ContentGalleryFirstNew
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Imagen O Video'
    verbose_name_plural = u'Segemento Imagen O Video'


class ContentGallerySecondInline(InlineBaseStackedInlineOrder):
    model = ContentGallerySecondNew
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Imagen O Video'
    verbose_name_plural = u'Segemento Imagen O Video'


class ContentGalleryThirdInline(InlineBaseStackedInlineOrder):
    model = ContentGalleryThirdNew
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Imagen O Video'
    verbose_name_plural = u'Segemento Imagen O Video'


class ContentGalleryFourthInline(InlineBaseStackedInlineOrder):
    model = ContentGalleryFourthNew
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Imagen O Video'
    verbose_name_plural = u'Segemento Imagen O Video'


class ContentGalleryFifthInline(InlineBaseStackedInlineOrder):
    model = ContentGalleryFifthNew
    min_num = 0
    max_num = 2
    extra = 0
    verbose_name = u'Segemento Imagen O Video'
    verbose_name_plural = u'Segemento Imagen O Video'


class ContentTextFirstInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextFirstNew
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTextSecondInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextSecondNew
    min_num = 0
    max_num = 2
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTextThirdInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextThirdNew
    min_num = 0
    max_num = 2
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTextFourthInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextFourthNew
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTextFifthInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextFifthNew
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTextSixthInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextSixthNew
    min_num = 0
    max_num = 2
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTextSeventhInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextSeventhNew
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentMediaFirstNewInline(InlineBaseTabularInlineOrder):
    model = ContentMediaFirstNew
    min_num = 0
    extra = 0
    verbose_name = u'Carrusel De Imagen'
    verbose_name_plural = u'Carrusel De Imagen'


@admin.register(New)
class NewAdmin(ModelBaseAdmin):
    list_display = ('get_code', 'title', 'get_register_date', 'get_my_order', 'is_active')
    list_filter = (IsActiveChoiceFieldFilter,)
    search_fields = ('id', 'title')
    form = NewForm

    inlines = [
        ContentTextFirstInline,  # 1  #2   #3    #4    #5
        ContentMediaFirstNewInline,
        ContentGalleryFirstInline,  # 2   #3    #4    #5   #6
        ContentTextImageFirstInline,  # 1                   #5
        ContentTextSecondInline,  # 2   #3(2) #4    #5   #6
        ContentGallerySecondInline,  # 4         #6
        ContentImageTextInline,  # 5   #6
        ContentTextImageSecondInline,  # 5
        ContentTextThirdInline,  # 4(2) #5
        ContentGalleryThirdInline,  # 5   #6
        ContentTextFourthInline,  # 4    #5   #6
        ContentGalleryFourthInline,  # 6
        ContentTextFifthInline,  # 6
        ContentGalleryFifthInline,  # 6(2)
        ContentTextSixthInline,  # 6(2)
        ContentTextSeventhInline,  # 6
    ]

    def get_code(self, obj):
        return f'{str(obj.id).zfill(4)}'

    get_code.short_description = u'Código'

    def get_my_order(self, obj):
        return obj.my_order

    get_my_order.short_description = u'Orden'

    def get_register_date(self, obj):
        return obj.register_date.strftime("%d/%m/%Y")

    get_register_date.short_description = u'Fecha de Registro'
    get_register_date.admin_order_field = 'register_date'

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        new = self.model.objects.get(id=object_id)
        extra_context['title'] = f'{new.title}'
        extra_context['templates'] = TEMPLATE_LIST_NEW
        extra_context['static_template_url'] = f'{settings.BASE_URL}/static/images/template/template_'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def add_view(self, request, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = 'Registrar Noticia'
        extra_context['templates'] = TEMPLATE_LIST_NEW
        extra_context['static_template_url'] = f'{settings.BASE_URL}/static/images/template/template_'
        return super().add_view(
            request, form_url='', extra_context=extra_context
        )

    def changelist_view(self, request, extra_context=None):
        extra_context = {'title': f'Noticias'}
        return super(NewAdmin, self).changelist_view(request, extra_context=extra_context)

    class Media:
        css = {
            "all": (
                'css/media_contents.css', 'css/inlines.css',
            )
        }

        js = (
            'js/media_contents.js',
        )


class MediaContentContactInline(InlineBaseTabularInlineOrder):
    model = MediaContentContact
    form = MediaContentContactForm
    verbose_name = u'Contactos ↑ ↓'
    verbose_name_plural = u'Contactos ↑ ↓'
    min_num = 1
    extra = 0
    fields = ('my_order', 'code', 'name', 'email')


class MediaContentJournalistVideoInline(InlineBaseTabularInlineOrder):
    model = MediaContentJournalistVideo
    form = MediaContentJournalistVideoForm
    verbose_name = u'Listado de Videos ↑ ↓'
    verbose_name_plural = u'Listado de Videos ↑ ↓'
    min_num = 1
    extra = 0
    fields = ('my_order', 'code', 'video')


class MediaContentJournalistPhotoInline(InlineBaseTabularInlineOrder):
    model = MediaContentJournalistPhoto
    form = MediaContentJournalistPhotoForm
    verbose_name = u'Listado de Fotos ↑ ↓'
    verbose_name_plural = u'Listado de Fotos ↑ ↓'
    min_num = 1
    extra = 0
    fields = ('my_order', 'code', 'image')


class MediaContentJournalistSpokesmanInline(InlineBaseTabularInlineOrder):
    model = MediaContentJournalistSpokesman
    form = MediaContentJournalistSpokesmanForm
    verbose_name = u'Listado Nuestros Voceros ↑ ↓'
    verbose_name_plural = u'Listado Nuestros Voceros ↑ ↓'
    min_num = 1
    extra = 0


class MediaContentJournalistInline(InlineBaseStackedInlineWithOutOrder):
    model = MediaContentJournalist
    verbose_name = u'Periodistas'
    verbose_name_plural = u'Periodistas'
    min_num = 1
    max_num = 1
    extra = 0


@admin.register(MediaContent)
class MediaContentAdmin(ModelBaseAdmin):
    inlines = [MediaContentJournalistInline, MediaContentJournalistSpokesmanInline, MediaContentJournalistPhotoInline,
               MediaContentJournalistVideoInline, MediaContentContactInline]
    form = MediaContentForm
    fields = ('seo_url', 'seo_title', 'seo_url_v2', 'seo_title_v2', 'title')

    def changelist_view(self, request, extra_context=None):

        if self.model.objects.all().count() == 1:
            finance = self.model.objects.filter().last()
            return redirect(reverse('admin:mediacontents_mediacontent_change', args=(finance.id,)))
        else:
            return redirect(reverse('admin:mediacontents_mediacontent_add'))

        return super(MediaContentAdmin, self).changelist_view(request, extra_context=extra_context)

    class Media:
        css = {
            "all": (
                'css/media_contents.css', 'css/inlines.css',
            )
        }


@admin.register(Theme)
class ThemeAdmin(ModelBaseAdmin):
    list_display = ('name', 'event', 'webinar')
    form = ThemeForms

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        theme = self.model.objects.get(id=object_id)
        extra_context['title'] = f'{theme.name}'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def add_view(self, request, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = 'Registrar Tema'
        return super().add_view(
            request, form_url='', extra_context=extra_context
        )

    def changelist_view(self, request, extra_context=None):
        extra_context = {'title': f'Temas'}
        return super(ThemeAdmin, self).changelist_view(request, extra_context=extra_context)

    class Media:
        css = {
            "all": (
                'css/vendor/sweetalert2.min.css', 'css/media_contents.css'
            )
        }
        js = (
            'js/vendor/sweetalert2.min.js', 'js/media_contents.js',
        )


@admin.register(EventWebinar)
class EventWebinarAdmin(ModelBaseAdmin):
    exclude = ('seo_url', 'seo_title', 'seo_description', 'seo_keyword', 'seo_image')

    def changelist_view(self, request, extra_context=None):

        if self.model.objects.all().count() == 1:
            finance = self.model.objects.filter().last()
            return redirect(reverse('admin:mediacontents_eventwebinar_change', args=(finance.id,)))
        else:
            return redirect(reverse('admin:mediacontents_eventwebinar_add'))

        return super(EventWebinarAdmin, self).changelist_view(request, extra_context=extra_context)

    class Media:
        css = {
            "all": (
                'css/media_contents.css',
            )
        }

        js = (
            'js/media_contents.js',
        )


class WebinarContactInline(InlineBaseStackedInlineWithOutOrder):
    model = WebinarContact
    verbose_name = 'Contactos'
    verbose_name_plural = 'Contactos'
    max_num = 1
    min_num = 0
    extra = 0


class WebinarFAQInline(InlineBaseTabularInlineOrder):
    model = WebinarFAQ
    form = WebinarFAQForm
    fields = ('code', 'question', 'answer')
    verbose_name = 'Preguntas Frecuentes ↑ ↓'
    verbose_name_plural = 'Preguntas Frecuentes ↑ ↓'
    min_num = 0
    extra = 0


class WebinarRegisterInline(InlineBaseStackedInlineWithOutOrder):
    model = WebinarRegister
    form = WebinarRegisterForm
    fields = (
        'title_register',
        'button_register',
        'button_url',
        'title_first', 'image_first', 'tagging_first', 'tagging_first_input', 'title_second', 'image_second',
        'tagging_second', 'tagging_second_input')
    verbose_name = 'Registrate'
    verbose_name_plural = 'Registrate'
    max_num = 1
    min_num = 0
    extra = 0


class WebinarSpeakersInline(InlineBaseTabularInlineOrder):
    model = WebinarSpeakers
    verbose_name = 'Listado de Ponentes ↑ ↓'
    verbose_name_plural = 'Listado de Ponentes ↑ ↓'
    max_num = 2
    min_num = 0
    extra = 0


class WebinarSponsorsInline(InlineBaseTabularInlineOrder):
    model = WebinarSponsors
    verbose_name = 'Listado de Patrocinadores ↑ ↓'
    verbose_name_plural = 'Listado de Patrocinadores ↑ ↓'
    max_num = 2
    min_num = 0
    extra = 0


class WebinarDetailInline(InlineBaseStackedInlineWithOutOrder):
    model = WebinarDetail
    form = WebinarDetailForm
    fields = ('register_date', 'schedule', 'platform', 'description', 'tagging', 'tagging_input', 'lower')
    verbose_name = 'Detalle'
    verbose_name_plural = 'Detalle'
    max_num = 0
    min_num = 1
    extra = 0


class WebinarBannerInline(InlineBaseStackedInlineWithOutOrder):
    model = WebinarBanner
    verbose_name = 'Banners'
    verbose_name_plural = 'Banners'
    max_num = 1
    min_num = 0
    extra = 0


@admin.register(Webinar)
class WebinarAdmin(ModelBaseAdmin):
    list_display = ('get_code', 'title', 'get_register_date', 'theme', 'is_active')
    form = WebinarForm
    fields = ('seo_url', 'seo_title', 'seo_description', 'seo_keyword', 'seo_image', 'code', 'title', 'description',
              'theme', 'register_date', 'main_image', 'is_active')
    readonly_fields = ('register_date',)
    search_fields = ('id', 'title')
    list_filter = (ThemeMediaContentFilter, IsActiveChoiceFieldFilter)
    inlines = [WebinarBannerInline, WebinarDetailInline, WebinarSponsorsInline, WebinarSpeakersInline,
               WebinarRegisterInline, WebinarFAQInline, WebinarContactInline]

    def get_code(self, obj):
        return str(obj.id).zfill(4)

    get_code.short_description = u'Código'

    def get_register_date(self, obj):
        return obj.register_date_internal

    get_register_date.short_description = u'Fecha de Registro'

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        webinar = self.model.objects.get(id=object_id)
        extra_context['title'] = f'{str(webinar.id).zfill(4)} {webinar.title}'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def add_view(self, request, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = 'Registrar Webinar'
        return super().add_view(
            request, form_url='', extra_context=extra_context
        )

    def changelist_view(self, request, extra_context=None):
        extra_context = {'title': 'Webinars'}
        return super(WebinarAdmin, self).changelist_view(request, extra_context=extra_context)

    class Media:
        css = {
            "all": (
                'css/vendor/sweetalert2.min.css', 'css/media_contents.css', 'css/inlines.css',
                'css/vendor/jquery.tagsinput.css'
            )
        }
        js = (
            'js/vendor/sweetalert2.min.js', 'js/media_contents.js', 'js/vendor/jquery.tagsinput.js'
        )
