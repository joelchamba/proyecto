from django.conf import settings
from django.db import models
class Cultivo(models.Model):
 CATEGORIAS=[("Hortaliza","Hortaliza"),("Fruta","Fruta"),("Hierba","Hierba aromática"),("Otro","Otro")]
 usuario=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="cultivos")
 nombre=models.CharField(max_length=100)
 categoria=models.CharField(max_length=20,choices=CATEGORIAS,default="Hortaliza")
 fecha_siembra=models.DateField()
 descripcion=models.TextField(blank=True)
 creado_en=models.DateTimeField(auto_now_add=True)
 class Meta:
  ordering=["-creado_en","nombre"]
  verbose_name="cultivo"
  verbose_name_plural="cultivos"
 def __str__(self): return self.nombre
