from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Cultivo
class RegistroForm(UserCreationForm):
 email=forms.EmailField(required=True,label="Correo electrónico")
 class Meta:
  model=User
  fields=("username","email","password1","password2")
  labels={"username":"Nombre de usuario"}
class CultivoForm(forms.ModelForm):
 class Meta:
  model=Cultivo
  fields=("nombre","categoria","fecha_siembra","descripcion")
  labels={"nombre":"Nombre del cultivo","categoria":"Categoría","fecha_siembra":"Fecha de siembra","descripcion":"Descripción (opcional)"}
  widgets={"fecha_siembra":forms.DateInput(attrs={"type":"date"}),"descripcion":forms.Textarea(attrs={"rows":3,"placeholder":"Cuidados, ubicación u observaciones..."})}
