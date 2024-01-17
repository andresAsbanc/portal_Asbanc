from django import forms
from .models import (OurHistories, ListRegulations, ListCommitteeStrategy, ListManager,
                     ListCovenantsPeru, ListCovenantsExternal, OurAssociations, UnionActivities, Regulations)
from app.commons.fields import ModelLinkWidget


class OurAssociationsForm(forms.ModelForm):
    seo_url = forms.SlugField(
        label=u'URL pestaña',
        max_length=200
    )

    seo_title = forms.CharField(
        label=u'Nombre de la pestaña',
        max_length=60,
    )

    class Meta:
        model = OurAssociations
        fields = "__all__"


class UnionActivitiesForm(forms.ModelForm):
    seo_url = forms.SlugField(
        label=u'URL pestaña',
        max_length=200
    )

    seo_title = forms.CharField(
        label=u'Nombre de la pestaña',
        max_length=60,
    )

    class Meta:
        model = UnionActivities
        fields = "__all__"


class RegulationsForm(forms.ModelForm):
    seo_url = forms.SlugField(
        label=u'URL pestaña',
        max_length=200
    )

    seo_title = forms.CharField(
        label=u'Nombre de la pestaña',
        max_length=60,
    )

    class Meta:
        model = Regulations
        fields = "__all__"


class OurHistoriesForms(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(OurHistoriesForms, self).__init__(*args, **kwargs)
        if self.instance.id is not None:
            self.fields['position'].widget = ModelLinkWidget(f'{self.instance.my_order}')
        else:
            self.fields['position'].widget = ModelLinkWidget('-')

    def clean_year(self):
        year = self.cleaned_data.get('year')
        if len(year) < 4:
            raise forms.ValidationError(u'El año debe tener almenos 4 numeros')
        elif not year.isdigit():
            raise forms.ValidationError(u'El año debe ser numerico')

        return year

    position = forms.CharField(
        label=u'',
        required=False
    )

    class Meta:
        model = OurHistories
        fields = "__all__"


class OurMemoriesForms(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(OurMemoriesForms, self).__init__(*args, **kwargs)
        if self.instance.id is not None:
            self.fields['position'].widget = ModelLinkWidget(f'{self.instance.my_order}')
        else:
            self.fields['position'].widget = ModelLinkWidget('-')

    position = forms.CharField(
        label=u'',
        required=False
    )

    class Meta:
        model = OurHistories
        fields = "__all__"


class ListRegulationsForms(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(ListRegulationsForms, self).__init__(*args, **kwargs)
        if self.instance.id is not None:
            self.fields['position'].widget = ModelLinkWidget(f'{self.instance.my_order}')
        else:
            self.fields['position'].widget = ModelLinkWidget('-')

    position = forms.CharField(
        label=u'',
        required=False
    )

    class Meta:
        model = ListRegulations
        fields = "__all__"


class ListCommitteeStrategyForms(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(ListCommitteeStrategyForms, self).__init__(*args, **kwargs)
        if self.instance.id is not None:
            self.fields['position'].widget = ModelLinkWidget(f'{self.instance.my_order}')
        else:
            self.fields['position'].widget = ModelLinkWidget('-')

    position = forms.CharField(
        label=u'',
        required=False
    )

    class Meta:
        model = ListCommitteeStrategy
        fields = "__all__"


class ListManagerForms(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(ListManagerForms, self).__init__(*args, **kwargs)
        if self.instance.id is not None:
            self.fields['position'].widget = ModelLinkWidget(f'{self.instance.my_order}')
        else:
            self.fields['position'].widget = ModelLinkWidget('-')

    position = forms.CharField(
        label=u'',
        required=False
    )

    class Meta:
        model = ListManager
        fields = "__all__"


class ListCovenantsPeruForms(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(ListCovenantsPeruForms, self).__init__(*args, **kwargs)
        if self.instance.id is not None:
            self.fields['position'].widget = ModelLinkWidget(f'{self.instance.my_order}')
        else:
            self.fields['position'].widget = ModelLinkWidget('-')

    position = forms.CharField(
        label=u'',
        required=False
    )

    class Meta:
        model = ListCovenantsPeru
        fields = "__all__"


class ListCovenantsExternalForms(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(ListCovenantsExternalForms, self).__init__(*args, **kwargs)
        if self.instance.id is not None:
            self.fields['position'].widget = ModelLinkWidget(f'{self.instance.my_order}')
        else:
            self.fields['position'].widget = ModelLinkWidget('-')

    position = forms.CharField(
        label=u'',
        required=False
    )

    class Meta:
        model = ListCovenantsExternal
        fields = "__all__"
