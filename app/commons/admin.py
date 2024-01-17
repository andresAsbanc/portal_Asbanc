from django.contrib import admin
from django import forms
from app.commons.supports import get_fields_textarea
from adminsortable2.admin import SortableInlineAdminMixin, SortableAdminMixin


class ModelBaseAdmin(admin.ModelAdmin):

    def formfield_for_dbfield(self, db_field, **kwargs):
        formfield = super(ModelBaseAdmin, self).formfield_for_dbfield(db_field, **kwargs)

        display_as_textfields = get_fields_textarea(self.model)

        if db_field.name in display_as_textfields:
            formfield.widget = forms.TextInput()
        return formfield


class ModelBaseAdminOrder(SortableAdminMixin, ModelBaseAdmin):
    pass


class InlineBaseTabularInlineWithOutOrder(admin.TabularInline):

    def formfield_for_dbfield(self, db_field, **kwargs):
        formfield = super(InlineBaseTabularInlineWithOutOrder, self).formfield_for_dbfield(db_field, **kwargs)

        display_as_textfields = get_fields_textarea(self.model)

        if db_field.name in display_as_textfields:
            formfield.widget = forms.TextInput()
        return formfield


class InlineBaseTabularInlineOrder(SortableInlineAdminMixin, InlineBaseTabularInlineWithOutOrder):
    pass


class InlineBaseStackedInlineWithOutOrder(admin.StackedInline):

    def formfield_for_dbfield(self, db_field, **kwargs):
        formfield = super(InlineBaseStackedInlineWithOutOrder, self).formfield_for_dbfield(db_field, **kwargs)

        display_as_textfields = get_fields_textarea(self.model)

        if db_field.name in display_as_textfields:
            formfield.widget = forms.TextInput()
        return formfield


class InlineBaseStackedInlineOrder(SortableInlineAdminMixin, InlineBaseStackedInlineWithOutOrder):
    pass
