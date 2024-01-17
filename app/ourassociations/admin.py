from .models import (OurAssociations, Beginning, ListAssociations, OurHistories, OurMemories, OurAssociationsExtra,
                     Regulations, ListRegulations, UnionActivities, ListCommitteeStrategy, ListManager,
                     ListCovenantsPeru, ListCovenantsExternal, Associations)
from .forms import (OurHistoriesForms, OurMemoriesForms, ListRegulationsForms, ListCommitteeStrategyForms,
                    ListManagerForms, ListCovenantsPeruForms, ListCovenantsExternalForms, OurAssociationsForm,
                    UnionActivitiesForm, RegulationsForm
                    )
from django.contrib import admin
from app.commons.admin import (ModelBaseAdmin, InlineBaseTabularInlineOrder, InlineBaseTabularInlineWithOutOrder,
                               InlineBaseStackedInlineWithOutOrder, InlineBaseStackedInlineOrder)
from django.shortcuts import redirect
from django.urls import reverse


class ListCovenantsExternalInline(InlineBaseTabularInlineOrder):
    model = ListCovenantsExternal
    form = ListCovenantsExternalForms
    fields = ('position', 'entity', 'text', 'image')
    extra = 0
    min_num = 0
    verbose_name = 'Listado Convenios Internacionales ↑ ↓'
    verbose_name_plural = 'Listado Convenios Internacionales ↑ ↓'


class ListCovenantsPeruInline(InlineBaseTabularInlineOrder):
    model = ListCovenantsPeru
    form = ListCovenantsPeruForms
    fields = ('position', 'entity', 'text', 'image')
    extra = 0
    min_num = 0
    verbose_name = 'Listado Convenios en Perú ↑ ↓'
    verbose_name_plural = 'Listado Convenios en Perú ↑ ↓'


class ListManagerInline(InlineBaseTabularInlineOrder):
    model = ListManager
    form = ListManagerForms
    fields = ('position', 'name', 'ubication', 'image')
    extra = 0
    min_num = 0
    verbose_name = 'Listado Gerentes ↑ ↓'
    verbose_name_plural = 'Listado Gerentes ↑ ↓'


class ListCommitteeStrategyInline(InlineBaseTabularInlineOrder):
    model = ListCommitteeStrategy
    form = ListCommitteeStrategyForms
    fields = ('position', 'title', 'image', 'text', 'group')
    extra = 0
    min_num = 0
    max_num = 6
    verbose_name = 'Lista Comite Estrategico ↑ ↓'
    verbose_name_plural = 'Lista Comite Estrategico ↑ ↓'


@admin.register(UnionActivities)
class UnionActivitiesAdmin(ModelBaseAdmin):
    list_display = ('id',)
    fields = ('seo_url', 'seo_title', 'title_committee_strategy', 'title_good_practices', 'text_good_practices',
              'file_good_practices', 'title_manager', 'title_covenants_peru', 'title_covenants_external')
    form = UnionActivitiesForm
    inlines = [ListCommitteeStrategyInline, ListManagerInline, ListCovenantsPeruInline, ListCovenantsExternalInline]

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = f'Modificar Actividad Gremial'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def changelist_view(self, request, extra_context=None):

        if self.model.objects.all().count() == 1:
            finance = self.model.objects.filter().last()
            return redirect(reverse('admin:ourassociations_unionactivities_change', args=(finance.id,)))
        else:
            return redirect(reverse('admin:ourassociations_unionactivities_add'))

        return super(UnionActivitiesAdmin, self).changelist_view(request, extra_context=extra_context)

    class Media:
        css = {
            "all": ('css/our_association.css',)
        }
        js = ('js/our_association.js',)


class ListRegulationsInline(InlineBaseTabularInlineOrder):
    model = ListRegulations
    form = ListRegulationsForms
    fields = ('position', 'title', 'image', 'text')
    extra = 0
    min_num = 0
    verbose_name = 'Lista Regulaciones ↑ ↓'
    verbose_name_plural = 'Lista Regulaciones ↑ ↓'


@admin.register(Regulations)
class RegulationAdmin(ModelBaseAdmin):
    list_display = ('id',)
    form = RegulationsForm
    fields = ('seo_url', 'seo_title', 'new_title', 'new_text', 'old_title', 'old_text')
    inlines = [ListRegulationsInline]

    def changelist_view(self, request, extra_context=None):

        if self.model.objects.all().count() == 1:
            finance = self.model.objects.filter().last()
            return redirect(reverse('admin:ourassociations_regulations_change', args=(finance.id,)))
        else:
            return redirect(reverse('admin:ourassociations_regulations_add'))

        return super(RegulationAdmin, self).changelist_view(request, extra_context=extra_context)

    class Media:
        css = {
            "all": ('css/our_association.css',)
        }

        js = ('js/our_association.js',)


class OurMemoriesInline(InlineBaseTabularInlineOrder):
    model = OurMemories
    form = OurMemoriesForms
    fields = ('position', 'title', 'file', 'image')
    extra = 0
    min_num = 0
    verbose_name = 'Nuestras Memorias ↑ ↓'
    verbose_name_plural = 'Nuestras Memorias ↑ ↓'


class OurHistoriesInline(InlineBaseTabularInlineOrder):
    model = OurHistories
    form = OurHistoriesForms
    fields = ('position', 'year', 'text', 'image')
    extra = 0
    min_num = 0
    verbose_name = 'Nuestra Historia ↑ ↓'
    verbose_name_plural = 'Nuestra Historia ↑ ↓'


class AssociationsInline(InlineBaseStackedInlineWithOutOrder):
    model = Associations
    extra = 0
    min_num = 1
    max_num = 1
    verbose_name = u'Asociados'
    verbose_name_plural = u'Asociados'


class ListAssociationsInline(InlineBaseTabularInlineWithOutOrder):
    model = ListAssociations
    extra = 0
    min_num = 0
    verbose_name = 'Lista de Asociados'
    verbose_name_plural = 'Lista de Asociados'


class OurAssociationsExtraInline(InlineBaseStackedInlineWithOutOrder):
    model = OurAssociationsExtra
    extra = 0
    min_num = 1
    max_num = 1
    verbose_name = 'Nuestra Asociación'
    verbose_name_plural = 'Nuestra Asociación'


class BeginningInline(InlineBaseStackedInlineWithOutOrder):
    model = Beginning
    max_num = 3
    min_num = 3
    extra = 0
    verbose_name = u'Principios'
    verbose_name_plural = u'Principios'


@admin.register(OurAssociations)
class OurAssociationsAdmin(ModelBaseAdmin):
    list_display = ['id']
    inlines = [BeginningInline, OurAssociationsExtraInline, AssociationsInline, ListAssociationsInline,
               OurHistoriesInline, OurMemoriesInline]
    fields = ('seo_url', 'seo_title', 'image', 'text')
    form = OurAssociationsForm

    def changelist_view(self, request, extra_context=None):

        if self.model.objects.all().count() == 1:
            finance = self.model.objects.filter().last()
            return redirect(reverse('admin:ourassociations_ourassociations_change', args=(finance.id,)))
        else:
            return redirect(reverse('admin:ourassociations_ourassociations_add'))

        return super(OurAssociationsAdmin, self).changelist_view(request, extra_context=extra_context)

    class Media:
        css = {
            "all": ('css/our_association.css',)
        }
        js = ('js/our_association.js',)
