from django.contrib import admin

from .forms import PostModelForm
from .models import Post, PostCategory, Comment
from ..commons.admin import ModelBaseAdmin


# Register your models here.
# admin.site.register(Post)

@admin.register(PostCategory)
class PostCategoryAdmin(ModelBaseAdmin):
    ...


@admin.register(Post)
class PostAdmin(ModelBaseAdmin):
    exclude = ('slug', )
    form = PostModelForm

    
@admin.register(Comment)
class CommentAdmin(ModelBaseAdmin):
    list_display = (
        'get_comment', 'get_author', 'get_state', 'get_register_date')

    readonly_fields = ('name', 'body', 'parent', 'author', 'parent_response', 'likes' )
    
    def has_add_permission(self, request):
        return False
    
    def has_delete_permission(self, request, obj=None):
        return False
    

    def get_comment(self, obj):
        return obj.body[0:100]
    
    def get_author(self, obj):
        return obj.name
    
    def get_state(self, obj):
        if obj.is_active:
            return "Aprobado"
        else:
            return "Pendiente"

    get_state.short_description = u'Estado'

    def get_register_date(self, obj):
        return obj.created_at.strftime("%d/%m/%Y %H:%M:%S")

    get_register_date.short_description = u'Fecha de Registro'