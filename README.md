# Huerto escolar — Django

Aplicación educativa para practicar el flujo URL → vista → modelo → plantilla. Permite crear una cuenta, iniciar sesión, registrar cultivos y cerrar sesión. Cada usuario consulta únicamente sus propios cultivos.

## Requisitos

- Windows 10/11
- Python 3.12 o superior
- Conexión a Internet para instalar Django la primera vez

## Instalación rápida

1. Descarga o clona este repositorio.
2. Abre la carpeta del proyecto en VS Code.
3. Ejecuta `instalar_windows.bat`.
4. Ejecuta `iniciar_servidor.bat`.
5. Abre `http://127.0.0.1:8000/` y crea una cuenta.

## Instalación manual en PowerShell

```powershell
py -3 -m venv .venv
.venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Si PowerShell bloquea la activación, usa directamente `.venv\\Scripts\\python.exe` en lugar de `python`.

## Pruebas

```powershell
.venv\\Scripts\\python.exe manage.py test cultivos
```

Las pruebas comprueban el registro, el acceso protegido, la asignación de cultivos al usuario y el aislamiento entre cuentas.

## Estructura importante

- `cultivos/models.py`: modelo de datos `Cultivo`.
- `cultivos/views.py`: registro, listado, creación y eliminación.
- `cultivos/forms.py`: validación de formularios.
- `cultivos/urls.py`: rutas de la aplicación.
- `templates/`: plantillas HTML.
- `static/css/estilos.css`: estilos visuales.
- `.gitignore`: excluye entornos virtuales, bases de datos y archivos temporales.
- `.github/workflows/pruebas.yml`: ejecuta comprobaciones y pruebas en GitHub Actions.

## Datos privados por usuario

El listado filtra con `Cultivo.objects.filter(usuario=request.user)`. Al guardar, la vista asigna `cultivo.usuario = request.user`; al eliminar, busca el registro usando también el propietario conectado.

**Nota:** `DEBUG=True` y la clave secreta configurada son únicamente para desarrollo local y aprendizaje. No se debe usar esta configuración para desplegar un sitio en producción.