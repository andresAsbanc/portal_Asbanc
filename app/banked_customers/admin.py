from app.commons.admin import (ModelBaseAdmin, InlineBaseTabularInlineOrder, InlineBaseStackedInlineWithOutOrder,
                               InlineBaseStackedInlineOrder)
from app.commons.filters_admin import IsActiveChoiceFieldFilter, ThemeBankedFilter, SubThemeBankedFilter
from .models import (ThemesBanked, SubThemeBanked, TipsBanked, ContentTextFirstBanked, ContentTextSecondBanked,
                     ContentGalleryFirstBanked, ContentGallerySecondBanked, ContentTextThirdBanked,
                     ContentTextFourthBanked, ContentImageBanked, ContentVideoBanked, ContentTextImageFirstBanked,
                     ContentTextImageSecondBanked, ContentImageTextBanked, ContentGalleryThirdBanked,
                     ContentGalleryFourthBanked, ContentTextFifthBanked, ContentGalleryFifthBanked,
                     ContentTextSixthBanked, ContentTextSeventhBanked)
from .forms import ThemeForms, SubThemeForms, TipsBankedForms
from app.commons.constants import TEMPLATE_LIST, TEMPLATE_LIST_TIPS
from django.conf import settings
from django.contrib import admin, messages


class ContentImageTextInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentImageTextBanked
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Imagen y Texto'
    verbose_name_plural = u'Segemento Imagen y Texto'


class ContentTextImageFirstInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextImageFirstBanked
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto y Imagen'
    verbose_name_plural = u'Segemento Texto y Imagen'


class ContentTextImageSecondInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextImageSecondBanked
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto y Imagen'
    verbose_name_plural = u'Segemento Texto y Imagen'


class ContentVideoInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentVideoBanked
    min_num = 0
    extra = 0
    verbose_name = u'Segemento Solo Video'
    verbose_name_plural = u'Segemento Solo Video'


class ContentImageInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentImageBanked
    min_num = 0
    extra = 0
    verbose_name = u'Segemento Solo Imagen'
    verbose_name_plural = u'Segemento Solo Imagen'


class ContentGalleryFirstInline(InlineBaseStackedInlineOrder):
    model = ContentGalleryFirstBanked
    min_num = 0
    max_num = 5
    extra = 0
    verbose_name = u'Segemento Imagen O Video'
    verbose_name_plural = u'Segemento Imagen O Video'


class ContentGallerySecondInline(InlineBaseStackedInlineOrder):
    model = ContentGallerySecondBanked
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Imagen O Video'
    verbose_name_plural = u'Segemento Imagen O Video'


class ContentGalleryThirdInline(InlineBaseStackedInlineOrder):
    model = ContentGalleryThirdBanked
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Imagen O Video'
    verbose_name_plural = u'Segemento Imagen O Video'


class ContentGalleryFourthInline(InlineBaseStackedInlineOrder):
    model = ContentGalleryFourthBanked
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Imagen O Video'
    verbose_name_plural = u'Segemento Imagen O Video'


class ContentGalleryFifthInline(InlineBaseStackedInlineOrder):
    model = ContentGalleryFifthBanked
    min_num = 0
    max_num = 2
    extra = 0
    verbose_name = u'Segemento Imagen O Video'
    verbose_name_plural = u'Segemento Imagen O Video'


class ContentTextFirstInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextFirstBanked
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTextSecondInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextSecondBanked
    min_num = 0
    max_num = 2
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTextThirdInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextThirdBanked
    min_num = 0
    max_num = 2
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTextFourthInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextFourthBanked
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTextFifthInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextFifthBanked
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTextSixthInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextSixthBanked
    min_num = 0
    max_num = 2
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


class ContentTextSeventhInline(InlineBaseStackedInlineWithOutOrder):
    model = ContentTextSeventhBanked
    min_num = 0
    max_num = 1
    extra = 0
    verbose_name = u'Segemento Texto'
    verbose_name_plural = u'Segemento Texto'


@admin.register(TipsBanked)
class TipsBankedAdmin(ModelBaseAdmin):
    list_display = ('get_code', 'title', 'relevant', 'get_register_date', 'theme', 'sub_theme', 'is_active')
    list_filter = (ThemeBankedFilter, SubThemeBankedFilter, IsActiveChoiceFieldFilter,)
    fields = ('seo_url', 'seo_title', 'seo_description', 'seo_keyword', 'seo_image',
              'code', 'title', 'relevant', 'register_date', 'theme', 'sub_theme', 'type', 'url', 'file', 'text',
              'is_active', 'template', 'related_content')
    search_fields = ('title',)
    form = TipsBankedForms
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
    ]

    def get_code(self, obj):
        return f'{str(obj.id).zfill(4)}'

    get_code.short_description = u'Código'
    get_code.admin_order_field = 'id'

    def get_register_date(self, obj):
        return obj.register_date.strftime("%d/%m/%Y")

    get_register_date.short_description = u'Fecha de Registro'
    get_register_date.admin_order_field = 'register_date'

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        service = self.model.objects.get(id=object_id)
        extra_context['title'] = f'{service.title}'
        extra_context['templates'] = TEMPLATE_LIST_TIPS
        extra_context['static_template_url'] = f'{settings.BASE_URL}/static/images/template/template_'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def add_view(self, request, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = 'Registrar Consejo'
        extra_context['templates'] = TEMPLATE_LIST_TIPS
        extra_context['static_template_url'] = f'{settings.BASE_URL}/static/images/template/template_'
        return super().add_view(
            request, form_url='', extra_context=extra_context
        )

    def changelist_view(self, request, extra_context=None):
        extra_context = {'title': f'Consejos'}
        return super(TipsBankedAdmin, self).changelist_view(request, extra_context=extra_context)

    class Media:
        css = {
            "all": ('css/vendor/sweetalert2.min.css', 'css/tips.css', 'css/inlines.css')
        }
        js = ('js/vendor/sweetalert2.min.js', 'js/tips.js',)


class SubThemeInline(InlineBaseTabularInlineOrder):
    model = SubThemeBanked
    form = SubThemeForms
    fields = ('position', 'title', 'is_active')
    min_num = 0
    extra = 0
    verbose_name = u'Sub Temas'
    verbose_name_plural = u'Sub Temas'


@admin.register(ThemesBanked)
class ThemeAdmin(ModelBaseAdmin):
    list_display = ('get_code', 'title', 'my_order', 'is_active')
    list_filter = (IsActiveChoiceFieldFilter,)
    fields = ('code', 'title', 'my_order', 'is_active')
    form = ThemeForms
    inlines = [SubThemeInline]

    actions = ('delete_groups',)

    def delete_groups(self, request, queryset):
        for qs in queryset:
            if qs.abstracttips_set.exists():
                return self.message_user(request, 'No puede eliminar temas con consejos asignados', messages.ERROR)
            else:
                self.model.objects.filter(pk=qs.pk).delete()

    delete_groups.short_description = u'Eliminar Tema/s'

    def has_delete_permission(self, request, obj=None):
        return False


    def get_code(self, obj):
        return f'{str(obj.id).zfill(4)}'

    get_code.short_description = u'Código'
    get_code.admin_order_field = 'id'

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        service = self.model.objects.get(id=object_id)
        extra_context['title'] = f'{service.title}'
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
                'css/themes.css',)
        }
        js = (
            'js/theme.js',)
