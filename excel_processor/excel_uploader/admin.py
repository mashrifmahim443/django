from django.contrib import admin
from .models import ExcelFile, ExcelData


@admin.register(ExcelFile)
class ExcelFileAdmin(admin.ModelAdmin):
    list_display = ['name', 'uploaded_at', 'processed']
    list_filter = ['processed', 'uploaded_at']
    search_fields = ['name']
    readonly_fields = ['uploaded_at']


@admin.register(ExcelData)
class ExcelDataAdmin(admin.ModelAdmin):
    list_display = ['excel_file', 'row_number', 'column_name', 'cell_value']
    list_filter = ['excel_file', 'column_name']
    search_fields = ['cell_value', 'column_name']
    raw_id_fields = ['excel_file']
