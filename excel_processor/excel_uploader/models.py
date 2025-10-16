from django.db import models
from django.utils import timezone


class ExcelFile(models.Model):
    """Model to store uploaded Excel files"""
    file = models.FileField(upload_to='excel_files/')
    name = models.CharField(max_length=255)
    uploaded_at = models.DateTimeField(default=timezone.now)
    processed = models.BooleanField(default=False)
    
    def __str__(self):
        return self.name


class ExcelData(models.Model):
    """Model to store processed Excel data"""
    excel_file = models.ForeignKey(ExcelFile, on_delete=models.CASCADE, related_name='data')
    row_number = models.IntegerField()
    column_name = models.CharField(max_length=255)
    cell_value = models.TextField()
    
    class Meta:
        unique_together = ['excel_file', 'row_number', 'column_name']
    
    def __str__(self):
        return f"{self.excel_file.name} - Row {self.row_number} - {self.column_name}"