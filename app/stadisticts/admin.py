from .models import (Rates, TrimesterReports, ListReports, BankingReports, ListBankingReports,
                     ContentImageBankingReports, ContentVideoBankingReports,
                     ContentImageTextBankingReports,
                     ContentTextFirstBankingReports, ContentTextSecondBankingReports, ContentTextThirdBankingReports,
                     ContentTextFourthBankingReports, ContentTextFifthBankingReports, ContentTextSixthBankingReports,
                     ContentTextSeventhBankingReports, ContentGalleryFirstBankingReports,
                     ContentGallerySecondBankingReports, ContentGalleryThirdBankingReports,
                     ContentGalleryFourthBankingReports, ContentGalleryFifthBankingReports,
                     ContentTextImageFirstBankingReports, ContentTextImageSecondBankingReports,
                     ContentTitleTextFourthBankingReports
                     )
# ContentTextVideoBankingReports, ContentVideoTextBankingReports (Models to Delete)
from .forms import (RateForms, ListReportForms, ListBankingReportsForms, ListBankingReportsInlineForms,
                    BankingReportsForms, TrimesterReportsForms)
from app.commons.admin import (ModelBaseAdmin, InlineBaseTabularInlineWithOutOrder, InlineBaseStackedInlineWithOutOrder,
                               InlineBaseStackedInlineOrder, InlineBaseTabularInlineOrder)
from app.commons.constants import TEMPLATE_LIST_BANCKING_CHOICES_LIST
from django.contrib import admin
from django.shortcuts import redirect
from django.urls import reverse
from django.conf import settings


class ContentImageTextInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentImageTextBankingReports
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Imagen y Texto'
    verbose_name_plural = u'Segemento Imagen y Texto'


class ContentTextImageFirstInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextImageFirstBankingReports
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto y Imagen'
    verbose_name_plural = u'Segemento Texto y Imagen'


class ContentTextImageSecondInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextImageSecondBankingReports
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto y Imagen'
    verbose_name_plural = u'Segemento Texto y Imagen'


class ContentVideoInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentVideoBankingReports
    min_num = 0
    extra = 0
    verbose_name = u'Segemento Solo Video'
    verbose_name_plural = u'Segemento Solo Video'


class ContentImageInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentImageBankingReports
    min_num = 0
    extra = 0
    verbose_name = u'Segemento Solo Imagen'
    verbose_name_plural = u'Segemento Solo Imagen'


class ContentGalleryFirstInline(InlineBaseStackedInlineOrder):
    model = ContentGalleryFirstBankingReports
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Imagen O Video'
    verbose_name_plural = u'Segemento Imagen O Video'


class ContentGallerySecondInline(InlineBaseStackedInlineOrder):
    model = ContentGallerySecondBankingReports
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Imagen O Video'
    verbose_name_plural = u'Segemento Imagen O Video'


class ContentGalleryThirdInline(InlineBaseStackedInlineOrder):
    model = ContentGalleryThirdBankingReports
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Imagen O Video'
    verbose_name_plural = u'Segemento Imagen O Video'


class ContentGalleryFourthInline(InlineBaseStackedInlineOrder):
    model = ContentGalleryFourthBankingReports
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Imagen O Video'
    verbose_name_plural = u'Segemento Imagen O Video'


class ContentGalleryFifthInline(InlineBaseStackedInlineOrder):
    model = ContentGalleryFifthBankingReports
    min_num = 0
    max_num = 2
    extra = 0
    fields = ('title', 'type', 'url', 'image_desktop', 'my_order')
    verbose_name = u'Segemento Imagen O Video'
    verbose_name_plural = u'Segemento Imagen O Video'


class ContentTextFirstInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextFirstBankingReports
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTitleTextFourthInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTitleTextFourthBankingReports
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Título Segemento Texto'
    verbose_name_plural = u'Título Segemento Texto'


class ContentTextSecondInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextSecondBankingReports
    min_num = 0
    max_num = 2
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTextThirdInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextThirdBankingReports
    min_num = 0
    max_num = 2
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTextFourthInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextFourthBankingReports
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTextFifthInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextFifthBankingReports
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTextSixthInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextSixthBankingReports
    min_num = 0
    max_num = 2
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTextSeventhInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextSeventhBankingReports
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


@admin.register(ListBankingReports)
class ListBankingReportsAdmin(ModelBaseAdmin):
    form = ListBankingReportsForms
    fields = (
        'seo_url', 'seo_title', 'seo_description', 'seo_keyword', 'seo_image','code', 'title', 'sub_title', 'register_date', 'type',
        'url', 'file', 'is_active', 'actualday', 'template')
    inlines = [ContentTextFirstInline,  # 1  #2   #3    #4    #5
               ContentGalleryFirstInline,  # 2   #3    #4    #5   #6
               ContentTextImageFirstInline,  # 1                   #5

               ContentTextSecondInline,  # 2   #3(2) #4    #5   #6
               ContentGallerySecondInline,  # 4         #6
               ContentImageTextInline,  # 5   #6
               ContentTextImageSecondInline,  # 5
               ContentTextThirdInline,  # 4(2) #5
               ContentGalleryThirdInline,  # 5   #6
               ContentTextFourthInline,  # 4    #5   #6
               ContentTitleTextFourthInline,
               ContentGalleryFourthInline,  # 6
               ContentTextFifthInline,  # 6
               ContentGalleryFifthInline,  # 6(2)
               ContentTextSixthInline,  # 6(2)
               ContentTextSeventhInline,  # 6
               ]

    def has_delete_permission(self, request, obj=None):
        return False

    def get_model_perms(self, request):
        return {}

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        report = self.model.objects.get(id=object_id)
        extra_context['title'] = f'{report.title}'
        extra_context['templates'] = TEMPLATE_LIST_BANCKING_CHOICES_LIST
        extra_context['static_template_url'] = f'{settings.BASE_URL}/static/images/template/template_'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def response_add(self, request, obj, post_url_continue=None):
        super().response_add(request, obj)
        return redirect(reverse('admin:stadisticts_listbankingreports_change', args=(obj.id,)))

    def response_change(self, request, obj, post_url_continue=None):
        super().response_change(request, obj)
        return redirect(reverse('admin:stadisticts_listbankingreports_change', args=(obj.id,)))

    class Media:
        css = {
            "all": (
                'css/vendor/sweetalert2.min.css',
                'css/banking_reports.css',
                'css/inlines.css'
            )
        }
        js = (
            'js/vendor/sweetalert2.min.js',
            'js/banking_reports.js',
            'js/list_banking_reports.js'
        )


class ListBankingReportsInlines(InlineBaseTabularInlineOrder):
    model = ListBankingReports
    form = ListBankingReportsInlineForms
    fields = ('my_order', 'title', 'sub_title', 'register_date', 'is_active', 'hyper_link')
    fk_name = 'banking_report'
    extra = 0
    min_num = 0
    verbose_name = 'Informes'
    verbose_name_plural = 'Informes'


@admin.register(BankingReports)
class BankingReportsAdmin(ModelBaseAdmin):
    inlines = [ListBankingReportsInlines]
    fields = ('seo_url', 'seo_title', 'text', 'actualday')
    form = BankingReportsForms

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = f'Informe Bancario'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def add_view(self, request, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = 'Registrar Informe Bancario'
        return super().add_view(
            request, form_url='', extra_context=extra_context
        )

    def changelist_view(self, request, extra_context=None):

        if self.model.objects.all().count() == 1:
            finance = self.model.objects.filter().last()
            return redirect(reverse('admin:stadisticts_bankingreports_change', args=(finance.id,)))
        else:
            return redirect(reverse('admin:stadisticts_bankingreports_add'))

        return super(BankingReportsAdmin, self).changelist_view(request, extra_context=extra_context)

    class Media:
        css = {
            "all": (
                'css/vendor/sweetalert2.min.css',
                'css/banking_reports.css',
            )
        }
        js = (
            'js/vendor/sweetalert2.min.js',
            'js/banking_base.js',
        )


class ListReportsInlines(InlineBaseTabularInlineOrder):
    model = ListReports
    form = ListReportForms
    fields = ('my_order', 'year', 'trimester', 'title', 'file_evolution')
    extra = 0
    min_num = 0
    verbose_name = u'Listado Reportes'
    verbose_name_plural = u'Listado Reportes'


@admin.register(TrimesterReports)
class TrimesterReportsAdmin(ModelBaseAdmin):
    list_display = ('get_code',)
    inlines = [ListReportsInlines]
    fields = ('seo_url', 'seo_title', 'text')
    form = TrimesterReportsForms

    def get_code(self, obj):
        return f'{str(obj.id).zfill(4)}'

    get_code.short_description = u'Código'
    get_code.admin_order_field = 'id'

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        report = self.model.objects.get(id=object_id)
        extra_context['title'] = f'Informe trimestra - {str(report.id).zfill(4)}'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def add_view(self, request, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = 'Registrar Tasa limabor'
        return super().add_view(
            request, form_url='', extra_context=extra_context
        )

    def changelist_view(self, request, extra_context=None):
        if self.model.objects.all().count() == 1:
            finance = self.model.objects.filter().last()
            return redirect(reverse('admin:stadisticts_trimesterreports_change', args=(finance.id,)))
        else:
            return redirect(reverse('admin:stadisticts_trimesterreports_add'))

        return super(TrimesterReportsAdmin, self).changelist_view(request, extra_context=extra_context)

    class Media:
        css = {
            "all": (
                'css/trimester_reports.css',
            )
        }
        js = (
            'js/trimester_reports.js',
        )


@admin.register(Rates)
class RatesAdmin(ModelBaseAdmin):
    form = RateForms
    fields = ('seo_url', 'seo_title', 'text', 'title_limabor', 'file_limabor',
              'title_evolution', 'file_evolution',
              'title_limabor_second', 'file_limabor_second',
              'title_limabor_third', 'file_limabor_third',
              'title_limabor_fourth', 'file_limabor_fourth',
              'title_limabor_fifth', 'file_limabor_fifth',
              'updated_date', 'pastday')

    def has_delete_permission(self, request, obj=None):
        return False

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = 'Tasa limabor'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def add_view(self, request, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = 'Registrar Tasa limabor'
        return super().add_view(
            request, form_url='', extra_context=extra_context
        )

    def changelist_view(self, request, extra_context=None):
        if self.model.objects.all().count() == 1:
            finance = self.model.objects.filter().last()
            return redirect(reverse('admin:stadisticts_rates_change', args=(finance.id,)))
        else:
            return redirect(reverse('admin:stadisticts_rates_add'))

        return super(RatesAdmin, self).changelist_view(request, extra_context=extra_context)

    class Media:
        css = {
            "all": (
                'css/vendor/sweetalert2.min.css',
                'css/rates.css',
            )
        }
        js = (
            'js/vendor/sweetalert2.min.js',
            'js/rates.js',
        )
