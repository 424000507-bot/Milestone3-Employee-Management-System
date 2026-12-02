import json
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Employee
from .forms import EmployeeForm

@login_required(login_url='login')
def dashboard_web(request):
    employees = Employee.objects.all().order_by('-date_hired')
    form = EmployeeForm()
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard_web')
    return render(request, 'myapp/index.html', {'employees': employees, 'form': form})

@csrf_exempt
def api_employees(request):
    if request.method == 'GET':
        employees = list(Employee.objects.values('id', 'name', 'position', 'department', 'is_active'))
        return JsonResponse({'employees': employees}, status=200)
    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            emp = Employee.objects.create(
                name=data['name'],
                position=data['position'],
                department=data.get('department', 'Operations'),
                is_active=data.get('is_active', True)
            )
            return JsonResponse({'message': 'Employee created', 'id': emp.id}, status=201)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)

@csrf_exempt
def api_employee_detail(request, pk):
    try:
        emp = Employee.objects.get(pk=pk)
    except Employee.DoesNotExist:
        return JsonResponse({'error': 'Employee not found'}, status=404)
    if request.method == 'PUT':
        data = json.loads(request.body)
        emp.name = data.get('name', emp.name)
        emp.position = data.get('position', emp.position)
        emp.department = data.get('department', emp.department)
        emp.is_active = data.get('is_active', emp.is_active)
        emp.save()
        return JsonResponse({'message': 'Employee updated'}, status=200)
    elif request.method == 'DELETE':
        emp.delete()
        return JsonResponse({'message': 'Employee deleted'}, status=200)