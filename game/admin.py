from django.contrib import admin
from django.utils.html import format_html
from .models import Level, Category, Question


@admin.register(Level)
class LevelAdmin(admin.ModelAdmin):
    list_display = ['name', 'order', 'category_count', 'view_categories_link']
    list_editable = ['order']  # Drag or edit order directly
    search_fields = ['name']
    ordering = ['order']

    def category_count(self, obj):
        return obj.categories.count()
    category_count.short_description = 'Categories'

    def view_categories_link(self, obj):
        if obj.categories.exists():
            url = f"/admin/game/category/?level__id__exact={obj.id}"
            return format_html('<a href="{}" target="_blank">View Categories →</a>', url)
        return "-"
    view_categories_link.short_description = 'Categories'


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'level', 'question_count']
    list_filter = ['level']  # Filter by level on the right
    search_fields = ['name']
    list_select_related = ['level']  # Faster loading

    def question_count(self, obj):
        return obj.questions.count()
    question_count.short_description = 'Questions'


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['question_text_preview', 'category', 'level_display', 'points', 'is_used']
    list_filter = ['category__level', 'category', 'points', 'is_used']
    search_fields = ['question_text', 'answer']
    list_editable = ['is_used']

    def level_display(self, obj):
        return obj.category.level.name if obj.category and obj.category.level else '-'
    level_display.short_description = 'Level'
    level_display.admin_order_field = 'category__level__name'

    def question_text_preview(self, obj):
        return obj.question_text[:80] + '...' if len(obj.question_text) > 80 else obj.question_text
    question_text_preview.short_description = 'Question'