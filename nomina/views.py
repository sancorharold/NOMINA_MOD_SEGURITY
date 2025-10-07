from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import redirect, render
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from django.db import IntegrityError

from nomina.forms import EmpleadoForm, RolPago
from nomina.models import Empleado, Nomina, NominaDetalle


# -------- Vistas principales --------

def Inicio(request):
    return render(request, 'Inicio.jinja')


def singout(request):
    logout(request)
    return redirect('Inicio')


def Secion(request):
    if request.method == "GET":
        return render(request, 'singup.jinja', {'form': UserCreationForm})
    else:
        if request.POST['password1'] == request.POST['password2']:
            try:
                user = User.objects.create_user(
                    username=request.POST['username'],
                    password=request.POST['password1']
                )
                user.save()
                login(request, user)
                return redirect('Lista')
            except IntegrityError:
                return render(request, 'singup.jinja', {
                    'form': UserCreationForm,
                    'error': 'El usuario ya existe'
                })
        return render(request, 'singup.jinja', {
            'form': UserCreationForm,
            'error': 'Las contraseñas no coinciden'
        })


def signin(request):
    if request.method == 'GET':
        return render(request, 'signin.jinja', {'form': AuthenticationForm})
    else:
        user = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user is None:
            return render(request, 'signin.jinja', {
                'form': AuthenticationForm,
                'error': "Tu usuario o contraseña está incorrecta"
            })
        else:
            login(request, user)
            return redirect('Lista')


# -------- CRUD Empleados --------

def Empleados(request):
    empleados = Empleado.objects.all()
    empleados_dict = [{
        "id": emp.pk,
        "Nombre": emp.nombre,
        "Cedula": emp.cedula,
        "Sueldo": emp.sueldo,
        "Cargo": emp.cargo,  # Ya no es objeto, es string
        "Departamento": emp.departamento  # Igual
    } for emp in empleados]
    return render(request, 'lista_nominas.jinja', {"table_body": empleados_dict})



def CrearEmpleado(request):
    if request.method == "POST":
        formulario = EmpleadoForm(request.POST)
        if formulario.is_valid():
            empleado = formulario.save()
            return redirect("Lista")
        else:
            return HttpResponse(formulario.errors.as_json())
    else:
        formulario = EmpleadoForm()
    return render(request, 'crear_empleado.jinja', {'formulario': formulario})


def UpdateEmpleado(request, id):
    if request.method == "POST":
        formulario = EmpleadoForm(request.POST, instance=Empleado.objects.get(pk=id))
        if formulario.is_valid():
            formulario.save()
            return HttpResponseRedirect("/listado/")
    else:
        empleado = Empleado.objects.get(pk=id)
        formulario = EmpleadoForm(instance=empleado)
    return render(request, 'update_empleado.jinja', {"formulario": formulario, 'id': id})


# -------- CRUD Nóminas --------

def Nominas(request):
    nominas = Nomina.objects.all()
    nominas_dict = [{
        "id": nomina.pk,
        "Anio Mes": nomina.aniomes,
        "Total Ingresos": nomina.tot_ing,
        "Total Descuentos": nomina.tot_des,
        "Neto": nomina.neto
    } for nomina in nominas]
    return render(request, 'nominas.jinja', {"table_body": nominas_dict})


def CrearNominas(request):
    if request.method == "POST":
        formulario = RolPago(request.POST)
        if formulario.is_valid():
            empleado = formulario.cleaned_data["empleado"]
            aniomes = formulario.cleaned_data["aniomes"]
            bono = float(formulario.cleaned_data['bono'])
            prestamo = float(formulario.cleaned_data['prestamo'])

            sueldo = float(empleado.sueldo)
            iess = sueldo * 0.0945

            tot_ing = sueldo + bono
            tot_des = iess + prestamo
            neto = tot_ing - tot_des

            nomina = Nomina.objects.create(
                aniomes=aniomes,
                tot_ing=tot_ing,
                tot_des=tot_des,
                neto=neto
            )

            NominaDetalle.objects.create(
                nomina=nomina,
                empleado=empleado,
                sueldo=sueldo,
                bono=bono,
                tot_ing=tot_ing,
                iess=iess,
                prestamo=prestamo,
                tot_des=tot_des,
                neto=neto
            )

            return redirect("Lista")
    else:
        formulario = RolPago()
    return render(request, 'crear_nominas.jinja', {'formulario': formulario})


def UpdateNomina(request, id):
    if request.method == "POST":
        formulario = RolPago(request.POST, instance=NominaDetalle.objects.get(pk=id))
        if formulario.is_valid():
            formulario.save()
            return HttpResponseRedirect("/listado/")
    else:
        detalle = NominaDetalle.objects.get(pk=id)
        formulario = RolPago(instance=detalle)
    return render(request, 'update_nomina.jinja', {"formulario": formulario, 'id': id})


# -------- Eliminar --------

def Eliminar(request, id, modelo):
    if modelo == "Empleado":
        obj = Empleado.objects.get(pk=id)
    elif modelo == "Nomina":
        obj = Nomina.objects.get(pk=id)
    obj.delete()
    return HttpResponseRedirect("/listado/")

