from datetime import date
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Cultivo
class HuertoEscolarTests(TestCase):
 def setUp(self):
  self.ana=User.objects.create_user(username="ana",password="ClaveSegura123!")
  self.luis=User.objects.create_user(username="luis",password="ClaveSegura123!")
  Cultivo.objects.create(usuario=self.ana,nombre="Tomate",categoria="Hortaliza",fecha_siembra=date(2026,12,1))
  Cultivo.objects.create(usuario=self.luis,nombre="Fresa",categoria="Fruta",fecha_siembra=date(2026,12,2))
 def test_usuario_solo_ve_sus_cultivos(self):
  self.client.login(username="ana",password="ClaveSegura123!")
  r=self.client.get(reverse("lista_cultivos")); self.assertContains(r,"Tomate"); self.assertNotContains(r,"Fresa")
 def test_usuario_no_puede_eliminar_cultivo_ajeno(self):
  f=Cultivo.objects.get(nombre="Fresa"); self.client.login(username="ana",password="ClaveSegura123!")
  r=self.client.post(reverse("eliminar_cultivo",args=[f.pk])); self.assertEqual(r.status_code,404); self.assertTrue(Cultivo.objects.filter(pk=f.pk).exists())
 def test_crear_cultivo_asigna_al_usuario_conectado(self):
  self.client.login(username="ana",password="ClaveSegura123!")
  r=self.client.post(reverse("crear_cultivo"),{"nombre":"Lechuga","categoria":"Hortaliza","fecha_siembra":"2026-12-10","descripcion":"Cerca de la ventana"})
  self.assertRedirects(r,reverse("lista_cultivos")); self.assertEqual(Cultivo.objects.get(nombre="Lechuga").usuario,self.ana)
 def test_registro_crea_usuario_y_inicia_sesion(self):
  r=self.client.post(reverse("registro"),{"username":"maria","email":"maria@example.com","password1":"ClaveMuySegura123!","password2":"ClaveMuySegura123!"})
  self.assertRedirects(r,reverse("lista_cultivos")); self.assertTrue(User.objects.filter(username="maria").exists()); self.assertTrue(r.wsgi_request.user.is_authenticated)
 def test_lista_protegida_para_visitantes(self):
  r=self.client.get(reverse("lista_cultivos")); self.assertRedirects(r,f"{reverse('login')}?next={reverse('lista_cultivos')}")
 def test_logout_cierra_sesion(self):
  self.client.login(username="ana",password="ClaveSegura123!")
  r=self.client.post(reverse("logout")); self.assertRedirects(r,reverse("login"))
  r=self.client.get(reverse("lista_cultivos")); self.assertRedirects(r,f"{reverse('login')}?next={reverse('lista_cultivos')}")
