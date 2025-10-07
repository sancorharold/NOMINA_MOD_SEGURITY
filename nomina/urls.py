from django.urls import path
from . import views

urlpatterns = [
    path("", views.Inicio, name="Inicio"),
    path("listado/", views.Empleados, name="Lista"),
    path("nominas_listado/", views.Nominas, name='ListadoNominas'),
    path("Secion/", views.Secion, name="Secion"),
    path("singout/", views.singout, name="singout"),
    path("signin/", views.signin, name="signin"),
    # Urls de creación
    path("crear_empleado", views.CrearEmpleado, name="Crear_Empleado"),
    path("crear_nominas/", views.CrearNominas, name="Crear_Nomina"),
    # Urls de actualización
    path("update_empleado/<int:id>/", views.UpdateEmpleado, name="Update_Empleado"),
    path("update_nomina/<int:id>/", views.UpdateNomina, name="Update_Nomina"),
    path('delate/<str:modelo>/<int:id>', views.Eliminar, name="Eliminar")
]
