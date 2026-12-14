import json
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils import timezone
from .models import Employee


# --- WEB PORTAL VIEWS ---

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("dashboard_web")
        else:
            return render(request, "myapp/login.html", {"error": "Invalid username or password"})
    return render(request, "myapp/login.html")


def logout_view(request):
    logout(request)
    return redirect("login")


def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        if User.objects.filter(username=username).exists():
            return render(request, "myapp/register.html", {"error": "Username already exists!"})
        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        return redirect("dashboard_web")
    return render(request, "myapp/register.html")


@login_required
def dashboard_web(request):
    employee = Employee.objects.filter(user=request.user).first()

    if request.method == "POST":
        action = request.POST.get("action")
        if action == "create_profile" and not employee:
            raw_salary = request.POST.get("salary")
            salary_val = raw_salary if raw_salary not in (None, "") else 0.00
            Employee.objects.create(
                user=request.user,
                name=request.POST.get("name") or request.user.username,
                position=request.POST.get("position") or "Staff",
                department=request.POST.get("department") or "General",
                salary=salary_val,
                is_active=True,
            )
        elif action == "time_in" and employee:
            employee.time_in = timezone.now()
            employee.time_out = None
            employee.save()
        elif action == "time_out" and employee:
            employee.time_out = timezone.now()
            employee.save()
        return redirect("dashboard_web")

    return render(request, "myapp/index.html", {"employee": employee})


# --- REST API ENDPOINTS (PARA SA TKINTER DESKTOP APP) ---

@csrf_exempt
def api_employees(request):
    if request.method == "GET":
        employees = Employee.objects.all()
        data = [
            {
                "id": emp.id,
                "name": emp.name,
                "position": emp.position,
                "department": emp.department,
                "salary": str(emp.salary),
                "time_in": emp.time_in.isoformat() if emp.time_in else None,
                "time_out": emp.time_out.isoformat() if emp.time_out else None,
                "is_active": emp.is_active,
            }
            for emp in employees
        ]
        return JsonResponse({"employees": data})

    elif request.method == "POST":
        body = json.loads(request.body)
        raw_salary = body.get("salary")
        salary_val = raw_salary if raw_salary not in (None, "") else 0.00
        emp = Employee.objects.create(
            name=body.get("name"),
            position=body.get("position"),
            department=body.get("department"),
            salary=salary_val,
            is_active=body.get("is_active", True),
        )
        return JsonResponse({"id": emp.id, "message": "Employee created"}, status=201)


@csrf_exempt
def api_employee_detail(request, pk):
    emp = get_object_or_404(Employee, pk=pk)

    if request.method == "PUT":
        body = json.loads(request.body)
        raw_salary = body.get("salary")
        emp.name = body.get("name", emp.name)
        emp.position = body.get("position", emp.position)
        emp.department = body.get("department", emp.department)
        if raw_salary not in (None, ""):
            emp.salary = raw_salary
        emp.is_active = body.get("is_active", emp.is_active)
        emp.save()
        return JsonResponse({"message": "Employee updated"})

    elif request.method == "DELETE":
        emp.delete()
        return JsonResponse({"message": "Employee deleted"})