from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import CultivoForm, RegistroForm
from .models import Cultivo
def registro(request):
 if request.user.is_authenticated: return redirect("lista_cultivos")
 if request.method=="POST":
  form=RegistroForm(request.POST)
  if form.is_valid():
   usuario=form.save(); login(request,usuario)
   messages.success(request,"Tu cuenta fue creada. ¡Bienvenido al huerto!")
   return redirect("lista_cultivos")
 else: form=RegistroForm()
 return render(request,"registration/registro.html",{"form":form})
@login_required
def lista_cultivos(request):
 cultivos=Cultivo.objects.filter(usuario=request.user)
 return render(request,"cultivos/lista.html",{"cultivos":cultivos})
@login_required
def crear_cultivo(request):
 if request.method=="POST":
  form=CultivoForm(request.POST)
  if form.is_valid():
   cultivo=form.save(commit=False); cultivo.usuario=request.user; cultivo.save()
   messages.success(request,"El cultivo se guardó correctamente.")
   return redirect("lista_cultivos")
 else: form=CultivoForm()
 return render(request,"cultivos/formulario.html",{"form":form})
@login_required
@require_POST
def eliminar_cultivo(request,pk):
 cultivo=get_object_or_404(Cultivo,pk=pk,usuario=request.user)
 cultivo.delete(); messages.success(request,"El cultivo fue eliminado.")
 return redirect("lista_cultivos")
