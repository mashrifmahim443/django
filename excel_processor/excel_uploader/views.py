from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views import View
import pandas as pd
import os
from .models import ExcelFile, ExcelData


def home(request):
    """Home page with file upload form"""
    return render(request, 'excel_uploader/home.html')


def upload_excel(request):
    """Handle Excel file upload and processing"""
    if request.method == 'POST':
        if 'excel_file' not in request.FILES:
            messages.error(request, 'No file selected')
            return redirect('home')
        
        excel_file = request.FILES['excel_file']
        
        # Validate file extension
        if not excel_file.name.endswith(('.xlsx', '.xls')):
            messages.error(request, 'Please upload a valid Excel file (.xlsx or .xls)')
            return redirect('home')
        
        # Create ExcelFile instance
        excel_record = ExcelFile.objects.create(
            file=excel_file,
            name=excel_file.name
        )
        
        try:
            # Process the Excel file
            process_excel_file(excel_record)
            messages.success(request, f'File "{excel_file.name}" uploaded and processed successfully!')
            return redirect('view_data', file_id=excel_record.id)
        except Exception as e:
            messages.error(request, f'Error processing file: {str(e)}')
            excel_record.delete()
            return redirect('home')
    
    return redirect('home')


def process_excel_file(excel_record):
    """Process uploaded Excel file and store data"""
    file_path = excel_record.file.path
    
    # Read Excel file
    df = pd.read_excel(file_path)
    
    # Store data in database
    for index, row in df.iterrows():
        for column_name, cell_value in row.items():
            # Convert cell value to string and handle NaN values
            cell_value_str = str(cell_value) if pd.notna(cell_value) else ''
            
            ExcelData.objects.create(
                excel_file=excel_record,
                row_number=index + 1,  # 1-based indexing
                column_name=str(column_name),
                cell_value=cell_value_str
            )
    
    # Mark as processed
    excel_record.processed = True
    excel_record.save()


def view_data(request, file_id):
    """Display processed Excel data"""
    try:
        excel_file = ExcelFile.objects.get(id=file_id)
        data = ExcelData.objects.filter(excel_file=excel_file).order_by('row_number', 'column_name')
        
        # Get unique column names for table headers
        columns = data.values_list('column_name', flat=True).distinct().order_by('column_name')
        
        # Group data by row
        rows_data = {}
        for item in data:
            if item.row_number not in rows_data:
                rows_data[item.row_number] = {}
            rows_data[item.row_number][item.column_name] = item.cell_value
        
        context = {
            'excel_file': excel_file,
            'columns': columns,
            'rows_data': rows_data,
        }
        
        return render(request, 'excel_uploader/view_data.html', context)
    
    except ExcelFile.DoesNotExist:
        messages.error(request, 'File not found')
        return redirect('home')


def file_list(request):
    """List all uploaded Excel files"""
    files = ExcelFile.objects.all().order_by('-uploaded_at')
    return render(request, 'excel_uploader/file_list.html', {'files': files})


def delete_file(request, file_id):
    """Delete an uploaded Excel file"""
    try:
        excel_file = ExcelFile.objects.get(id=file_id)
        # Delete associated data
        ExcelData.objects.filter(excel_file=excel_file).delete()
        
        # Delete the file from filesystem
        if excel_file.file and os.path.exists(excel_file.file.path):
            os.remove(excel_file.file.path)
        
        # Delete the record
        excel_file.delete()
        messages.success(request, 'File deleted successfully')
    except ExcelFile.DoesNotExist:
        messages.error(request, 'File not found')
    
    return redirect('file_list')