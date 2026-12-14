import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models
class Migration(migrations.Migration):
 initial=True
 dependencies=[migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
 operations=[migrations.CreateModel(name="Cultivo",fields=[("id",models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name="ID")),("nombre",models.CharField(max_length=100)),("categoria",models.CharField(choices=[("Hortaliza","Hortaliza"),("Fruta","Fruta"),("Hierba","Hierba aromática"),("Otro","Otro")],default="Hortaliza",max_length=20)),("fecha_siembra",models.DateField()),("descripcion",models.TextField(blank=True)),("creado_en",models.DateTimeField(auto_now_add=True)),("usuario",models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,related_name="cultivos",to=settings.AUTH_USER_MODEL))],options={"verbose_name":"cultivo","verbose_name_plural":"cultivos","ordering":["-creado_en","nombre"]})]
