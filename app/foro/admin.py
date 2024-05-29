from django.contrib import admin

from .forms import PostModelForm
from .models import Post, PostCategory, Comment, PostFiles, PostLink
from ..commons.admin import InlineBaseTabularInlineWithOutOrder, ModelBaseAdmin


# Register your models here.
# admin.site.register(Post)

@admin.register(PostCategory)
class PostCategoryAdmin(ModelBaseAdmin):
    ...


class PostFilesInline(InlineBaseTabularInlineWithOutOrder):
    model = PostFiles
    exclude = ['created_at', 'type']
    extra = 0
    min_num = 0
    verbose_name = u'Enlace'
    verbose_name_plural = u'Enlaces'


class PostLinksInline(InlineBaseTabularInlineWithOutOrder):
    model = PostLink
    exclude = ['created_at']
    extra = 0
    min_num = 0
    verbose_name = u'Archivo'
    verbose_name_plural = u'Archivos'

@admin.register(Post)
class PostAdmin(ModelBaseAdmin):
    inlines = [PostFilesInline, PostLinksInline]
    exclude = ('slug', 'likes', 'image', 'url')
    list_display = (
        'title', 'author', 'is_active')
    form = PostModelForm

    
@admin.register(Comment)
class CommentAdmin(ModelBaseAdmin):
    list_display = (
        'get_parent','get_comment', 'get_author', 'get_state', 'get_register_date' )

    readonly_fields = ('name', 'body', 'parent', 'author', 'parent_response', 'likes' )
    
    def has_add_permission(self, request):
        return False
    
    def has_delete_permission(self, request, obj=None):
        return False
    
    def get_parent(self, obj):
        return obj.parent
    get_parent.short_description = u'Tema'

    def get_comment(self, obj):
        return obj.body[0:100]
    get_comment.short_description = u'Comentario'

    def get_author(self, obj):
        return obj.name
    get_author.short_description = u'Autor'

    def get_state(self, obj):
        if obj.is_active:
            return "Aprobado"
        else:
            return "Pendiente"

    get_state.short_description = u'Estado'

    def get_register_date(self, obj):
        return obj.created_at.strftime("%d/%m/%Y %H:%M:%S")

    get_register_date.short_description = u'Fecha de Registro'