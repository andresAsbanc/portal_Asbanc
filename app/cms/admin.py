from .models import (Home, HomeBanner, Contact, OtherPages, OtherPagesReclamations, OtherPagesReclamationsService,
                     OtherPagesReclamationsServiceDetail, Glossary, Faq, Question, PrivatePolicy, Policy,
                     Term, TermConditions, RateSimulations, Simulations, FooterInternal, HeaderFooter, HeaderInternal,
                     SocialNetwork, GlossaryCategory, FaqGroup, GlossaryStartWith, SocialNetworkIcons)

from .forms import (HomeForm, HomeBannerForm, ContactForm, OtherPagesForm, OtherPagesReclamationsServiceForm,
                    OtherPagesReclamationsServiceDetailForm, GlossaryForm)
from app.commons.admin import (ModelBaseAdmin, InlineBaseTabularInlineOrder, InlineBaseStackedInlineOrder)
from app.commons.filters_admin import StateFilter, OriginFilter, CategoryGlossaryFilter
from django.shortcuts import redirect
from django.contrib import admin
from django.urls import reverse, path
from django.utils.safestring import mark_safe
from django.db.models import Q

import nested_admin


@admin.register(FaqGroup)
class FaqGroupAdmin(ModelBaseAdmin):
    def get_model_perms(self, request):
        return {}

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(GlossaryCategory)
class GlossaryCategoryAdmin(ModelBaseAdmin):

    def get_model_perms(self, request):
        return {}

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


class SocialNetworkInline(InlineBaseTabularInlineOrder):
    model = SocialNetwork
    extra = 0
    min_num = 0
    verbose_name = u'Red Social'
    verbose_name_plural = u'Red Social'


class FooterInternalInline(InlineBaseTabularInlineOrder):
    model = FooterInternal
    extra = 0
    min_num = 0
    verbose_name = u'Footer'
    verbose_name_plural = u'Footer'


class HeaderInternalInline(InlineBaseTabularInlineOrder):
    model = HeaderInternal
    extra = 0
    min_num = 0
    verbose_name = u'Header'
    verbose_name_plural = u'Header'


@admin.register(HeaderFooter)
class HeaderFooterAdmin(ModelBaseAdmin):
    inlines = [HeaderInternalInline, FooterInternalInline, SocialNetworkInline]

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = f'Header Footer'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def add_view(self, request, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = f'Header Footer'
        return super().add_view(
            request, form_url='', extra_context=extra_context
        )

    def changelist_view(self, request, extra_context=None):
        if self.model.objects.all().count() == 1:
            finance = self.model.objects.filter().last()
            return redirect(reverse('admin:cms_headerfooter_change', args=(finance.id,)))
        else:
            return redirect(reverse('admin:cms_headerfooter_add'))

        return super(HeaderFooterAdmin, self).changelist_view(request, extra_context=extra_context)

    class Media:
        css = {
            "all": (
                'css/header_footer.css',
                'css/inlines.css',
            )
        }


class SimulationsInline(InlineBaseTabularInlineOrder):
    model = Simulations
    extra = 0
    min_num = 1
    verbose_name = u'Lista de Simuladores ↑ ↓'
    verbose_name_plural = u'Lista de Simuladores ↑ ↓'


@admin.register(RateSimulations)
class RateSimulationsAdmin(ModelBaseAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    inlines = [SimulationsInline]

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        rate = self.model.objects.get(id=object_id)
        extra_context['title'] = f'{rate.name}'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def add_view(self, request, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = f'Simulador de Tasas y Gastos'
        return super().add_view(
            request, form_url='', extra_context=extra_context
        )

    class Media:
        css = {
            "all": (
                'css/inlines.css',
            )
        }


class TermInline(InlineBaseTabularInlineOrder):
    model = Term
    extra = 0
    verbose_name = u'Terminos y Condiciones'
    verbose_name_plural = u'Terminos y Condiciones'


@admin.register(TermConditions)
class TermConditionsAdmin(ModelBaseAdmin):
    inlines = [TermInline]

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = f'Terminos y Condiciones'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def add_view(self, request, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = f'Agregar Terminos y Condiciones'
        return super().add_view(
            request, form_url='', extra_context=extra_context
        )

    def changelist_view(self, request, extra_context=None):
        if self.model.objects.all().count() == 1:
            finance = self.model.objects.filter().last()
            return redirect(reverse('admin:cms_termconditions_change', args=(finance.id,)))
        else:
            return redirect(reverse('admin:cms_termconditions_add'))

        return super(PrivatePolicyAdmin, self).changelist_view(request, extra_context=extra_context)

    class Media:
        css = {
            "all": (
                'css/policy.css',
            )
        }

        js = ('js/policy.js',)


class PolicyInline(InlineBaseTabularInlineOrder):
    model = Policy
    extra = 0
    verbose_name = u'Policias de Privacidad'
    verbose_name_plural = u'Policias de Privacidad'


@admin.register(PrivatePolicy)
class PrivatePolicyAdmin(ModelBaseAdmin):
    inlines = [PolicyInline]

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = f'Politicas de Privacidad'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def add_view(self, request, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = f'Agregar Politicas de Privacidad'
        return super().add_view(
            request, form_url='', extra_context=extra_context
        )

    def changelist_view(self, request, extra_context=None):
        if self.model.objects.all().count() == 1:
            finance = self.model.objects.filter().last()
            return redirect(reverse('admin:cms_privatepolicy_change', args=(finance.id,)))
        else:
            return redirect(reverse('admin:cms_privatepolicy_add'))

        return super(PrivatePolicyAdmin, self).changelist_view(request, extra_context=extra_context)

    class Media:
        css = {
            "all": (
                'css/policy.css',
            )
        }

        js = ('js/policy.js',)


class QuestionInline(InlineBaseTabularInlineOrder):
    model = Question
    verbose_name = u'Pregunta Frecuente'
    verbose_name_plural = u'Pregunta Frecuente'
    extra = 0
    min_num = 0


@admin.register(Faq)
class FaqAdmin(ModelBaseAdmin):
    inlines = [QuestionInline]

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = f'Preguntas'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def add_view(self, request, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = f'Agregar Preguntas'
        return super().add_view(
            request, form_url='', extra_context=extra_context
        )

    def changelist_view(self, request, extra_context=None):
        if self.model.objects.all().count() == 1:
            finance = self.model.objects.filter().last()
            return redirect(reverse('admin:cms_faq_change', args=(finance.id,)))
        else:
            return redirect(reverse('admin:cms_faq_add'))

        return super(FaqAdmin, self).changelist_view(request, extra_context=extra_context)

    class Media:
        css = {
            "all": (
                'css/faq.css',
            )
        }

        js = ('js/faq.js',)


@admin.register(Glossary)
class GlossaryAdmin(ModelBaseAdmin):
    list_display = ('term', 'get_meaning', 'category')
    list_filter = (CategoryGlossaryFilter,)
    search_fields = ('term',)
    form = GlossaryForm
    actions = ['delete_queryset']

    def has_delete_permission(self, request, obj=None):
        return False

    def delete_queryset(self, request, queryset):
        term_list = queryset.values_list('term', flat=True).distinct()
        term_list_char = [term[0] for term in term_list]
        queryset.delete()
        for term_char in term_list_char:
            if not self.model.objects.filter(term__startswith=term_char).exists():
                GlossaryStartWith.objects.filter(char=term_char).delete()

    delete_queryset.short_description = "Eliminar Termino seleccionado/s"

    def get_meaning(self, obj):
        return mark_safe(obj.meaning)

    get_meaning.short_description = u'Significado'

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        glossary = self.model.objects.get(id=object_id)
        extra_context['title'] = f'{glossary.term}'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def add_view(self, request, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = f'Agregar Glosario'
        return super().add_view(
            request, form_url='', extra_context=extra_context
        )

    def changelist_view(self, request, extra_context=None):
        extra_context = {'title': f'Glosario'}
        return super(GlossaryAdmin, self).changelist_view(request, extra_context=extra_context)


class OtherPagesReclamationsServiceDetailInline(nested_admin.NestedStackedInline):
    model = OtherPagesReclamationsServiceDetail
    form = OtherPagesReclamationsServiceDetailForm
    extra = 1
    verbose_name = u'Libro de Reclamaciones Servicios Detalle'
    verbose_name_plural = u'Libro de Reclamaciones Servicios Detalle'
    min_num = 0


class OtherPagesReclamationsServiceInline(nested_admin.NestedStackedInline):
    model = OtherPagesReclamationsService
    form = OtherPagesReclamationsServiceForm
    inlines = [OtherPagesReclamationsServiceDetailInline]
    extra = 1
    verbose_name = u'Libro de Reclamaciones Servicios'
    verbose_name_plural = u'Libro de Reclamaciones Servicios'
    min_num = 0


class OtherPagesReclamationsInline(nested_admin.NestedStackedInline):
    model = OtherPagesReclamations
    inlines = [OtherPagesReclamationsServiceInline]
    extra = 1
    verbose_name = u'Libro de Reclamaciones'
    verbose_name_plural = u'Libro de Reclamaciones'
    min_num = 1
    max_num = 1


@admin.register(OtherPages)
class OtherPagesAdmin(ModelBaseAdmin, nested_admin.NestedModelAdmin):
    form = OtherPagesForm
    inlines = [OtherPagesReclamationsInline]
    fieldsets = [
        (None, {'fields': ['cookie_message']}),
        ('Contacto Whatsapp', {'fields': ['show_wsp_number', 'wsp_number']}),
        ('Pantalla Contacto', {'fields': ['contact_email', 'contact_address', 'contact_mobile']}),
        ('Pantalla Glosario', {'fields': ['glossary_title', 'tagging_first', 'tagging_first_input']}),
        ('Pantalla Tasas y Gastos', {'fields': ['re_title', 're_description']}),
        ('Preguntas Frecuentes', {'fields': ['faq_title', 'tagging', 'tagging_input']}),
    ]

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = f'Otras Paginas'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def add_view(self, request, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = f'Otras Paginas'
        return super().add_view(
            request, form_url='', extra_context=extra_context
        )

    def changelist_view(self, request, extra_context=None):

        if self.model.objects.all().count() == 1:
            finance = self.model.objects.filter().last()
            return redirect(reverse('admin:cms_otherpages_change', args=(finance.id,)))
        else:
            return redirect(reverse('admin:cms_otherpages_add'))

        return super(OtherPagesAdmin, self).changelist_view(request, extra_context=extra_context)

    class Media:
        css = {
            "all": (
                'css/vendor/sweetalert2.min.css',
                'css/vendor/jquery.tagsinput.css',
                'css/other_pages.css',
            )
        }
        js = ('js/vendor/sweetalert2.min.js',
              'js/vendor/jquery.tagsinput.js',
              'js/other_pages.js',)


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = (
        'get_code', 'get_register_date', 'origin', 'get_origin', 'title', 'motive', 'get_comment', 'get_state')
    search_fields = ('name', 'motive', 'title')
    list_filter = (StateFilter, OriginFilter)
    form = ContactForm
    fieldsets = [
        (None, {'fields': ['code', 'register_date', 'origin', 'origin_value', 'title', 'motive', 'comment', 'state',
                           'note']}),
        ('Datos de Contacto', {'fields': ['get_full_name', 'mobile', 'email']}),
    ]
    readonly_fields = ('register_date', 'origin', 'title', 'motive', 'comment', 'get_full_name', 'mobile', 'email')

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    def get_state(self, obj):
        return obj.get_state_display()

    get_state.short_description = u'Estado'

    def get_comment(self, obj):
        return obj.comment[0:100]

    get_comment.short_description = u'Comentario'

    def get_code(self, obj):
        return obj.code

    get_code.short_description = u'Código'

    def get_register_date(self, obj):
        return obj.register_date.strftime("%d/%m/%Y")

    get_register_date.short_description = u'Fecha de Registro'
    get_register_date.admin_order_field = 'register_date'

    def get_full_name(self, obj):
        return f'{obj.name}'

    get_full_name.short_description = 'Nombre Completo'

    def get_origin(self, obj):
        return obj.get_origin_html

    get_origin.short_description = u'Origen'

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        service = self.model.objects.get(id=object_id)
        extra_context['title'] = f'[{str(service.id).zfill(4)}] {service.name}'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def changelist_view(self, request, extra_context=None):
        extra_context = {'title': f'Solicitud de Contacto'}
        return super(ContactAdmin, self).changelist_view(request, extra_context=extra_context)

    def get_urls(self):
        urls = super(ContactAdmin, self).get_urls()
        custom_urls = [
            path('emit/', self.admin_site.admin_view(self.report_service),
                 name='report-export-contact'),
        ]

        return custom_urls + urls

    def report_service(self, request, *args, **kwargs):
        qfilter = Q(id__isnull=False)
        status = request.GET.get('status')
        origin = request.GET.get('origin')

        if status:
            qfilter.add(Q(status=status, ), qfilter.connector)
        if origin:
            qfilter.add(Q(origin=origin, ), qfilter.connector)

        contacts = Contact.objects.filter(qfilter).order_by('-id')
        return Contact.generate_report(contacts)


class HomeBannerInline(InlineBaseTabularInlineOrder):
    model = HomeBanner
    form = HomeBannerForm
    fields = ('code', 'image_desktop', 'image_mobile', 'color_button', 'color_text_button', 'text_button', 'url')
    verbose_name = u'Listado de Banners'
    verbose_name_plural = u'Listado de Banners'
    extra = 0
    min_num = 1
    max_num = 3


@admin.register(Home)
class HomeAdmin(ModelBaseAdmin):
    inlines = [HomeBannerInline]
    form = HomeForm
    exclude = ('seo_description', 'seo_keyword', 'seo_title', 'seo_image',)

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):

        if self.model.objects.all().count() == 1:
            finance = self.model.objects.filter().last()
            return redirect(reverse('admin:cms_home_change', args=(finance.id,)))
        else:
            return redirect(reverse('admin:cms_home_add'))

        return super(HomeAdmin, self).changelist_view(request, extra_context=extra_context)

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = f'Home'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def add_view(self, request, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = f'Home'
        return super().add_view(
            request, form_url='', extra_context=extra_context
        )

    class Media:
        css = {
            "all": (
                'css/inlines.css',
                'css/home.css',
            )
        }
        js = ('js/home.js',)


@admin.register(SocialNetworkIcons)
class SocialNetworkIconsAdmin(admin.ModelAdmin):
    list_display = ('option', 'logo')
    