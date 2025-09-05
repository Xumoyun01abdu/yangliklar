from django.contrib import admin
from django.utils.safestring import mark_safe

from .models import Category, News, Comment

admin.site.register(Category)

class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0


class NewsAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'category', 'created', 'updated', 'views', 'get_img']
    list_display_links = ['title']
    list_editable = ['category']
    list_filter = ['category', 'published']
    date_hierarchy = 'created'
    search_fields = ['title', 'description', 'category__name']
    list_per_page = 5
    inlines = [CommentInline]
    readonly_fields = ['views']

    def get_img(self, obj):
        if obj.image:
            return mark_safe('<img src="%s" / width = "150">' % obj.image.url)
        else:
            return ''
    get_img.short_description = 'Rasmi'


admin.site.register(News, NewsAdmin)