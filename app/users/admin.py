from django.contrib import admin, messages
from django.contrib.auth import admin as auth_admin
from django.contrib.auth import get_user_model
from app.commons.filters_admin import GroupsManagerAdmin
from django.contrib.auth.admin import GroupAdmin
from django.contrib.auth.models import Group
from app.users.forms import UserChangeForm, UserCreationForm

User = get_user_model()


@admin.register(User)
class UserAdmin(auth_admin.UserAdmin):
    form = UserChangeForm
    add_form = UserCreationForm
    fieldsets = (("Información de Login", {"fields": ("name",)}),) + auth_admin.UserAdmin.fieldsets
    list_display = ["username", "email", "get_full_name", "get_group", "is_active"]
    search_fields = ["name", "first_name", "last_name", "email"]
    list_filter = ('is_superuser', 'is_active', GroupsManagerAdmin)

    def get_full_name(self, obj):
        return f'{obj.first_name} {obj.last_name}'

    get_full_name.short_description = u'Nombre Completo'

    def get_group(self, obj):
        return obj.groups.last() if obj.groups else ''

    get_group.short_description = u'Perfil'

    class Media:
        js = ('js/users.js',)


class GroupsAdmin(GroupAdmin):
    list_display = ["name", "is_active"]

    actions = ('delete_groups',)

    def has_delete_permission(self, request, obj=None):
        return False

    def delete_groups(self, request, queryset):
        for qs in queryset:
            if qs.user_set.exists():
                return self.message_user(request, 'No puede eliminar perfiles con usuarios asignados', messages.ERROR)
            else:
                self.model.objects.filter(pk=qs.pk).delete()


    delete_groups.short_description = u'Eliminar Perfil/s'

    def changelist_view(self, request, extra_context=None):
        extra_context = {'title': 'Perfiles'}
        return super(GroupsAdmin, self).changelist_view(request, extra_context=extra_context)

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = 'Información Perfil'
        return super().change_view(
            request, object_id, form_url, extra_context=extra_context,
        )

    def add_view(self, request, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['title'] = 'Añadir Perfil'
        return super().add_view(
            request, form_url='', extra_context=extra_context
        )


admin.site.unregister(Group)
admin.site.register(Group, GroupsAdmin)
