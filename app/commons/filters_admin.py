from django.contrib.admin import SimpleListFilter
from django.contrib.auth.models import Group

from .constants import ACTIVE, DESACTIVATED, WAIT, PROCESS, CLOSE, STATE_CONTACT, ORIGIN_CHOICES
from app.banked_customers.models import ThemesBanked, SubThemeBanked, TipsBanked
from app.no_banked_customers.models import ThemesNoBanked, SubThemeNoBanked, TipsNoBanked
from app.service.models import Types, Services
from app.mediacontents.models import Theme, Event
from app.cms.models import GlossaryCategory


class CategoryGlossaryFilter(SimpleListFilter):
    template = 'django_admin_listfilter_dropdown/dropdown_filter.html'
    title = 'Categorias'
    parameter_name = 'glossary'

    def lookups(self, request, model_admin):
        glossary = GlossaryCategory.objects.all()
        return [(gr.id, gr) for gr in glossary]

    def queryset(self, request, queryset):
        return queryset.filter(category_id=self.value()) if self.value() else queryset


class EventFilter(SimpleListFilter):
    template = 'django_admin_listfilter_dropdown/dropdown_filter.html'
    title = 'Evento'
    parameter_name = 'event'

    def lookups(self, request, model_admin):
        services = Event.objects.filter(is_active=ACTIVE).order_by('-register_date')
        return [(gr.id, gr.title) for gr in services]

    def queryset(self, request, queryset):
        return queryset.filter(event=self.value()) if self.value() else queryset


class OriginFilter(SimpleListFilter):
    template = 'django_admin_listfilter_dropdown/dropdown_filter.html'
    title = 'Fuente'
    parameter_name = 'origin'

    def lookups(self, request, model_admin):
        return ORIGIN_CHOICES

    def queryset(self, request, queryset):
        return queryset.filter(origin=self.value()) if self.value() else queryset


class StateFilter(SimpleListFilter):
    template = 'django_admin_listfilter_dropdown/dropdown_filter.html'
    title = 'Estado'
    parameter_name = 'status'

    def lookups(self, request, model_admin):
        return STATE_CONTACT

    def queryset(self, request, queryset):
        return queryset.filter(state=self.value()) if self.value() else queryset


class ServiceFilter(SimpleListFilter):
    template = 'django_admin_listfilter_dropdown/dropdown_filter.html'
    title = 'Servico'
    parameter_name = 'service'

    def lookups(self, request, model_admin):
        services = Services.objects.all()
        return [(gr.id, gr) for gr in services]

    def queryset(self, request, queryset):
        return queryset.filter(service_id=self.value()) if self.value() else queryset


class StatusChoiceFieldFilter(SimpleListFilter):
    template = 'django_admin_listfilter_dropdown/dropdown_filter.html'
    title = 'Estado'
    parameter_name = 'status'

    def lookups(self, request, model_admin):
        return [(WAIT, 'Por Atender'), (PROCESS, 'En Proceso'), (CLOSE, 'Cerrado'), ]

    def queryset(self, request, queryset):
        return queryset.filter(status=self.value()) if self.value() else queryset


class GroupsManagerAdmin(SimpleListFilter):
    title = u'Perfil'
    parameter_name = 'group__id__exact'

    def lookups(self, request, model_admin):
        groups = Group.objects.all()
        return [(gr.id, gr) for gr in groups]

    def queryset(self, request, queryset):
        if self.value():
            return queryset.filter(id=self.value())
        return queryset


class ThemeNoBankedFilter(SimpleListFilter):
    template = 'django_admin_listfilter_dropdown/dropdown_filter.html'
    title = 'Tema'
    parameter_name = 'theme'

    def lookups(self, request, model_admin):
        theme_id = TipsNoBanked.objects.all().values_list('theme_id', flat=True)
        themes = ThemesNoBanked.objects.filter(id__in=list(theme_id))
        return [(th.id, th) for th in themes]

    def queryset(self, request, queryset):
        return queryset.filter(theme_id=self.value()) if self.value() else queryset


class SubThemeNoBankedFilter(SimpleListFilter):
    template = 'django_admin_listfilter_dropdown/dropdown_filter.html'
    title = 'Sub Tema'
    parameter_name = 'sub_theme'

    def lookups(self, request, model_admin):
        theme_id = TipsNoBanked.objects.all().values_list('sub_theme_id', flat=True)
        sub_themes = SubThemeNoBanked.objects.filter(id__in=list(theme_id))
        return [(th.id, th) for th in sub_themes]

    def queryset(self, request, queryset):
        return queryset.filter(sub_theme_id=self.value()) if self.value() else queryset


class ThemeBankedFilter(SimpleListFilter):
    template = 'django_admin_listfilter_dropdown/dropdown_filter.html'
    title = 'Tema'
    parameter_name = 'theme'

    def lookups(self, request, model_admin):
        theme_id = TipsBanked.objects.all().values_list('theme_id', flat=True)
        themes = ThemesBanked.objects.filter(id__in=list(theme_id))
        return [(th.id, th) for th in themes]

    def queryset(self, request, queryset):
        return queryset.filter(theme_id=self.value()) if self.value() else queryset


class SubThemeBankedFilter(SimpleListFilter):
    template = 'django_admin_listfilter_dropdown/dropdown_filter.html'
    title = 'Sub Tema'
    parameter_name = 'sub_theme'

    def lookups(self, request, model_admin):
        theme_id = TipsBanked.objects.all().values_list('sub_theme_id', flat=True)
        sub_themes = SubThemeBanked.objects.filter(id__in=list(theme_id))
        return [(th.id, th) for th in sub_themes]

    def queryset(self, request, queryset):
        return queryset.filter(sub_theme_id=self.value()) if self.value() else queryset


class IsActiveFilter(SimpleListFilter):
    template = 'django_admin_listfilter_dropdown/dropdown_filter.html'
    title = 'Estado'
    parameter_name = 'is_active'

    def lookups(self, request, model_admin):
        return [(True, 'Activado'), (False, 'Desactivado'), ]

    def queryset(self, request, queryset):
        return queryset.filter(is_active=self.value()) if self.value() else queryset


class IsActiveChoiceFieldFilter(SimpleListFilter):
    template = 'django_admin_listfilter_dropdown/dropdown_filter.html'
    title = 'Estado'
    parameter_name = 'is_active'

    def lookups(self, request, model_admin):
        return [(ACTIVE, 'Activado'), (DESACTIVATED, 'Desactivado'), ]

    def queryset(self, request, queryset):
        return queryset.filter(is_active=self.value()) if self.value() else queryset


class TypesFilter(SimpleListFilter):
    template = 'django_admin_listfilter_dropdown/dropdown_filter.html'
    title = 'Tipo'
    parameter_name = 'types'

    def lookups(self, request, model_admin):
        return [(ty.id, ty.name) for ty in Types.objects.all().order_by('my_order')]

    def queryset(self, request, queryset):
        return queryset.filter(type=self.value()) if self.value() else queryset


class ThemeMediaContentFilter(SimpleListFilter):
    template = 'django_admin_listfilter_dropdown/dropdown_filter.html'
    title = 'Tema'
    parameter_name = 'theme'

    def lookups(self, request, model_admin):
        return [(tm.id, tm.name) for tm in Theme.objects.filter(webinar=True).order_by('id')]

    def queryset(self, request, queryset):
        return queryset.filter(theme=self.value()) if self.value() else queryset


class ThemeEventMediaContentFilter(SimpleListFilter):
    template = 'django_admin_listfilter_dropdown/dropdown_filter.html'
    title = 'Tema'
    parameter_name = 'theme'

    def lookups(self, request, model_admin):
        return [(tm.id, tm.name) for tm in Theme.objects.filter(event=True).order_by('id')]

    def queryset(self, request, queryset):
        return queryset.filter(theme=self.value()) if self.value() else queryset
