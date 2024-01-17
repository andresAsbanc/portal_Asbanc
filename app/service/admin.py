from app.commons.admin import (ModelBaseAdmin, InlineBaseStackedInlineWithOutOrder, InlineBaseStackedInlineOrder,
                               )
from app.commons.filters_admin import IsActiveFilter, TypesFilter, ServiceFilter, StatusChoiceFieldFilter
from django.contrib import admin, messages
from .models import (Types, Services, Contacts,
                     ContentImageServices, ContentVideoServices,
                     ContentImageTextServices,
                     ContentTextFirstServices, ContentTextSecondServices, ContentTextThirdServices,
                     ContentTextFourthServices, ContentTextFifthServices, ContentTextSixthServices,
                     ContentTextSeventhServices, ContentGalleryFirstServices,
                     ContentGallerySecondServices, ContentGalleryThirdServices,
                     ContentGalleryFourthServices, ContentGalleryFifthServices,
                     ContentTextImageFirstServices, ContentTextImageSecondServices,
                     ButtonItemService
                     )
from .forms import TypesForms, ServicesForms, ContactsForms
from app.commons.constants import CLOSE, TEMPLATE_LIST_SERVICE
from django.utils.safestring import mark_safe
from django.urls import reverse
from django.conf import settings


@admin.register(Contacts)
class ContactsAdmin(ModelBaseAdmin):
    list_display = (
        'get_code', 'name', 'mobile', 'email', 'comment', 'type', 'service', 'get_register_date', 'status')
    list_filter = (StatusChoiceFieldFilter, TypesFilter, ServiceFilter)
    form = ContactsForms
    search_fields = ('name', 'email')
    fields = (
        'code', 'name', 'mobile', 'email', 'comment', 'type', 'service', 'register_date', 'updated_date',
        'updated_user', 'asbanc_comment', 'status')
    actions = ('close_register',)

    def get_code(self, obj):
        redirect_obj = mark_safe(
            f"<a href='{reverse('admin:service_contacts_change', args=(obj.id,))}?action=edit'>{str(obj.id).zfill(4)}</a>")
        return redirect_obj

    get_code.short_description = u'Código'
    get_code.admin_order_field = 'id'

    def get_register_date(self, obj):
        return obj.register_date.strftime("%d/%m/%Y")

    get_register_date.short_description = u'Fecha de Registro'
    get_register_date.admin_order_field = 'register_date'

    def close_register(self, request, queryset):
        queryset.update(status=CLOSE)
        return self.message_user(request, 'Se completo el proceso.', messages.SUCCESS)

    close_register.short_description = u'Cerrar'

    def has_delete_permission(self, request, obj=None):
        return False

    def has_add_permission(self, request):
        return False

    def get_form(self, request, obj=None, **kwargs):
        AdminForm = super(ContactsAdmin, self).get_form(request, obj, **kwargs)

        class AdminFormWithRequest(AdminForm):
            def __new__(cls, *args, **kwargs):
                kwargs['request_user'] = request.user
                return AdminForm(*args, **kwargs)

        return AdminFormWithRequest

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        # contanct = self.model.objects.get(id=object_id)
        # f'[{contanct.register_date.strftime("%m/%d/%Y")}] {contanct.name} ([{contanct.updated_date.strftime("%m/%d/%Y")}] {contanct.updated_user})'
        extra_context[
            'title'] = 'Editar Solicitud'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def changelist_view(self, request, extra_context=None):
        extra_context = {'title': f'Solicitudes de Contacto'}
        return super(ContactsAdmin, self).changelist_view(request, extra_context=extra_context)

    def get_readonly_fields(self, request, obj=None):
        if request.GET.get('action') == 'edit':
            ro = ['name', 'last_name', 'mobile', 'email', 'comment', 'type', 'service', 'register_date', 'updated_date']
            return ro
        return super(ContactsAdmin, self).get_readonly_fields(request=request)

    class Media:
        css = {
            "all": ('css/services.css',)
        }
        js = ('js/services.js',)


class ContentImageTextInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentImageTextServices
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Imagen y Texto'
    verbose_name_plural = u'Segemento Imagen y Texto'


class ContentTextImageFirstInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextImageFirstServices
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto y Imagen'
    verbose_name_plural = u'Segemento Texto y Imagen'
    fields = ('title', 'text', 'type', 'url', 'image_desktop')


class ContentTextImageSecondInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextImageSecondServices
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto y Imagen'
    verbose_name_plural = u'Segemento Texto y Imagen'


class ContentVideoInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentVideoServices
    min_num = 0
    extra = 0
    verbose_name = u'Segemento Solo Video'
    verbose_name_plural = u'Segemento Solo Video'


class ContentImageInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentImageServices
    min_num = 0
    extra = 0
    verbose_name = u'Segemento Solo Imagen'
    verbose_name_plural = u'Segemento Solo Imagen'


class ContentGalleryFirstInline(InlineBaseStackedInlineOrder):
    model = ContentGalleryFirstServices
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Imagen O Video'
    verbose_name_plural = u'Segemento Imagen O Video'


class ContentGallerySecondInline(InlineBaseStackedInlineOrder):
    model = ContentGallerySecondServices
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Imagen O Video'
    verbose_name_plural = u'Segemento Imagen O Video'


class ContentGalleryThirdInline(InlineBaseStackedInlineOrder):
    model = ContentGalleryThirdServices
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Imagen O Video'
    verbose_name_plural = u'Segemento Imagen O Video'


class ContentGalleryFourthInline(InlineBaseStackedInlineOrder):
    model = ContentGalleryFourthServices
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Imagen O Video'
    verbose_name_plural = u'Segemento Imagen O Video'


class ContentGalleryFifthInline(InlineBaseStackedInlineOrder):
    model = ContentGalleryFifthServices
    min_num = 0
    max_num = 2
    extra = 0
    verbose_name = u'Segemento Imagen O Video'
    verbose_name_plural = u'Segemento Imagen O Video'


class ContentTextFirstInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextFirstServices
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTextSecondInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextSecondServices
    min_num = 0
    max_num = 2
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'
    fields = ('title', 'text')


class ContentTextThirdInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextThirdServices
    min_num = 0
    max_num = 2
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTextFourthInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextFourthServices
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTextFifthInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextFifthServices
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTextSixthInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextSixthServices
    min_num = 0
    max_num = 2
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTextSeventhInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextSeventhServices
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ButtonItemServiceInline(InlineBaseStackedInlineWithOutOrder):
    model = ButtonItemService
    max_num = 1
    extra = 0
    verbose_name = 'Boton'
    verbose_name_plural = 'Boton'


@admin.register(Services)
class ServicesAdmin(ModelBaseAdmin):
    form = ServicesForms
    fields = (
        'seo_url', 'seo_title', 'seo_description', 'seo_keyword', 'seo_image','code', 'title', 'type', 'my_order', 'register_date',
        'image', 'file', 'description', 'template', 'is_active')
    list_display = ('get_code', 'title', 'get_order', 'get_register_date', 'type', 'get_is_active')
    list_filter = (IsActiveFilter, TypesFilter)
    search_fields = ('title',)
    readonly_fields = ('register_date',)
    inlines = [
        ContentTextFirstInline,  # 1  #2   #3    #4    #5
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
        ButtonItemServiceInline,
]

    def get_order(self, obj):
        return f'{obj.my_order}' if obj.my_order != 0 else '-'

    get_order.short_description = u'Orden'
    get_order.admin_order_field = 'my_orden'

    def get_code(self, obj):
        return f'{str(obj.id).zfill(4)}'

    get_code.short_description = u'Código'
    get_code.admin_order_field = 'id'

    def get_register_date(self, obj):
        return obj.register_date.strftime("%d/%m/%Y")

    get_register_date.short_description = u'Fecha de Registro'
    get_register_date.admin_order_field = 'register_date'

    def get_is_active(self, obj):
        return 'Activado' if obj.is_active else 'Desactivado'

    get_is_active.short_description = u'Estado'
    get_is_active.admin_order_field = 'is_active'

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        service = self.model.objects.get(id=object_id)
        extra_context['title'] = f'{service.title}'
        extra_context['templates'] = TEMPLATE_LIST_SERVICE
        extra_context['static_template_url'] = f'{settings.BASE_URL}/static/images/template/template_'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def add_view(self, request, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = 'Registrar Servicio'
        extra_context['templates'] = TEMPLATE_LIST_SERVICE
        extra_context['static_template_url'] = f'{settings.BASE_URL}/static/images/template/template_'
        return super().add_view(
            request, form_url='', extra_context=extra_context
        )

    def changelist_view(self, request, extra_context=None):
        extra_context = {'title': f'Servicios'}
        return super(ServicesAdmin, self).changelist_view(request, extra_context=extra_context)

    class Media:
        css = {
            "all": (
                'css/vendor/sweetalert2.min.css',
                'css/services.css',
                'css/inlines.css')
        }
        js = (
            'js/vendor/sweetalert2.min.js',
            'js/services.js',)


@admin.register(Types)
class TypesAdmin(ModelBaseAdmin):
    list_display = ('name', 'my_order')
    form = TypesForms
    actions = ('delete_groups',)

    def has_add_permission(self, request):
        return False if len(self.model.objects.all()) >= 5 else True

    def delete_groups(self, request, queryset):
        for qs in queryset:
            if qs.services_set.exists() or qs.contacts_set.exists():
                return self.message_user(request, 'No puede eliminar tipos con servicios/contacto asignados', messages.ERROR)
            else:
                self.model.objects.filter(pk=qs.pk).delete()

    delete_groups.short_description = u'Eliminar Tipo/s'

    def has_delete_permission(self, request, obj=None):
        return False

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = 'Tipo de Servicio'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def add_view(self, request, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = 'Añadir Tipo de Servicio'
        return super().add_view(
            request, form_url='', extra_context=extra_context
        )

    def changelist_view(self, request, extra_context=None):
        extra_context = {'title': f'Tipo de Servicio'}
        return super(TypesAdmin, self).changelist_view(request, extra_context=extra_context)

    class Media:
        css = {
            "all": ('css/services.css',)
        }
        js = ('js/services.js',)
