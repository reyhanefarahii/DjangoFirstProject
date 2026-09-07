from django.contrib import admin
from blog.models import Post,Contact,Category,Newsletter,Comment
from django_summernote.admin import SummernoteModelAdmin

class PostAdmin(SummernoteModelAdmin):
    # date_hierarchy = 'published_date'
    list_display = ['title' ,'login_req','author','counted_view','status','published_date','created_date']
    empty_value_display = "nothing here :D"
    list_filter = ('status',)
    search_fields = ['title','content']
    summernote_fields = ('content',)

class ContactAdmin(admin.ModelAdmin):
    date_hierarchy = 'created_date'
    list_display = ['name','email','created_date']
    list_filter = ('email',)
    search_fields = ['name', 'message']

class CommentAdmin(admin.ModelAdmin):
    date_hierarchy = 'created_date'
    list_display = ['name','post','approved','created_date']
    list_filter = ('email',)
    search_fields = ['name', 'message']
# Register your models here.
admin.site.register(Comment,CommentAdmin)
admin.site.register(Post,PostAdmin)
admin.site.register(Contact,ContactAdmin)
admin.site.register(Category)
admin.site.register(Newsletter)
