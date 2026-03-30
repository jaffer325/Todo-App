from django.contrib import admin 
from .models import Todo 


class TodoAdmin(admin.ModelAdmin):
    list_display = ['title', 'date','user']
    search_fields = ['date','title']
    list_filter = ['date']


admin.site.register(Todo, TodoAdmin)

