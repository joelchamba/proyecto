# Lista para practicar y demostrar en el laboratorio

Marca cada punto únicamente después de realizarlo tú mismo y poder explicarlo.

## Antes de iniciar
- [ ] Abrí el proyecto en VS Code.
- [ ] Revisé .gitignore y comprendí por qué no se sube .venv ni db.sqlite3.
- [ ] Instalé Django y ejecuté las migraciones.

## Demostración
- [ ] Registré un primer usuario.
- [ ] Inicié sesión con ese usuario.
- [ ] Creé un cultivo y comprobé que aparece en mi lista.
- [ ] Cerré sesión.
- [ ] Registré un segundo usuario.
- [ ] Comprobé que el segundo usuario no ve los cultivos del primero.
- [ ] Ejecuté las pruebas automáticas.

## Diez comprobaciones
1. [ ] El servidor inicia sin errores.
2. [ ] La página principal solicita iniciar sesión si no hay sesión.
3. [ ] Se puede registrar un usuario.
4. [ ] No se duplica un nombre de usuario.
5. [ ] Se puede iniciar sesión con credenciales correctas.
6. [ ] Una contraseña incorrecta no permite entrar.
7. [ ] Se puede crear un cultivo.
8. [ ] El cultivo queda asociado al usuario creador.
9. [ ] Un segundo usuario no ve el cultivo del primero.
10. [ ] Se puede cerrar sesión y las páginas protegidas solicitan autenticación.

## Explicación
- URL: dirección que conecta una solicitud con una vista.
- Vista: procesa la solicitud, consulta o guarda datos y devuelve una respuesta.
- Modelo: define los datos guardados en la base de datos.
- Plantilla: HTML que ve el usuario.

Esta lista prepara la demostración, pero no reemplaza las actividades interactivas de las lecciones 0 a 14.
