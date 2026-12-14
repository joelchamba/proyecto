from django.urls import path
from . import views
urlpatterns=[path("",views.lista_cultivos,name="lista_cultivos"),path("registro/",views.registro,name="registro"),path("cultivos/nuevo/",views.crear_cultivo,name="crear_cultivo"),path("cultivos/<int:pk>/eliminar/",views.eliminar_cultivo,name="eliminar_cultivo")]
