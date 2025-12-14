from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('game.urls')),
]

admin.site.site_header = "Jeopardy English Game Admin"
admin.site.site_title = "Jeopardy Admin"
admin.site.index_title = "Welcome! Manage Categories & Questions"