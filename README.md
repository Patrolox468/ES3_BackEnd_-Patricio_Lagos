# Tienda de juegos de mesa

Sitio web y API REST de una tienda de juegos de mesa, hecha con Django y Django REST Framework. Permite ver el catálogo, crear una cuenta, hacer pedidos y consultar o modificar datos por una API protegida con JWT.

**Aplicación publicada:** https://pato67.pythonanywhere.com/

## Integrantes

- Patricio Lagos Véliz (GitHub: [Patrolox468](https://github.com/Patrolox468))

## Cómo ejecutar el proyecto en local

Se necesita Python 3.12 o superior (Django 6.1 no funciona con versiones anteriores).

```
git clone https://github.com/Patrolox468/ES3_BackEnd_-Patricio_Lagos
cd ES3_BackEnd_-Patricio_Lagos
py -3.13 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py runserver
```

En Linux o macOS el entorno se crea con `python3 -m venv .venv` y se activa con `source .venv/bin/activate`.

Luego abrir http://127.0.0.1:8000/. El repositorio incluye la base de datos SQLite de desarrollo (`db.sqlite3`) con los usuarios y datos de prueba, y las imágenes de los juegos (`media/`), así que no hace falta cargar nada más. No se necesita configurar variables de entorno en local: sin ellas el proyecto usa una clave de desarrollo y el modo depuración encendido.

### Variables de entorno (servidor)

| Variable | Para qué sirve | Valor en el servidor |
|---|---|---|
| `SECRET_KEY` | Clave secreta de Django | una clave propia, no está en el repositorio |
| `DEBUG` | Modo depuración | `False` |
| `ALLOWED_HOSTS` | Dominios permitidos (separados por coma) | `pato67.pythonanywhere.com` |
| `CSRF_TRUSTED_ORIGINS` | Orígenes de confianza para formularios (separados por coma) | `https://pato67.pythonanywhere.com` |

## Usuarios de prueba

| Usuario | Contraseña | Grupo | Staff | Superusuario |
|---|---|---|---|---|
| admin | Inacap.2026 | Ninguno | Sí | Sí |
| bodega | Inacap.2026 | Bodega | Sí | No |
| cliente1 | Inacap.2026 | Ninguno | No | No |
| cliente2 | Inacap.2026 | Ninguno | No | No |

`cliente1` y `cliente2` tienen al menos 2 pedidos cada uno. El panel de administración está en `/admin/`.

## Rutas del sitio

| Ruta | Descripción |
|---|---|
| `/` | Catálogo, con búsqueda por nombre y filtro por categoría |
| `/juego/<id>/` | Detalle de un juego y formulario de pedido (exige sesión para pedir) |
| `/registro/` | Crear una cuenta (correo único) |
| `/login/` | Iniciar sesión |
| `/logout/` | Cerrar sesión (solo por POST, desde el botón "Salir") |
| `/mis-pedidos/` | Pedidos de la cuenta con sesión iniciada |
| `/comprobante/<código>/` | Comprobante de un pedido propio (uno ajeno da 404) |
| `/admin/` | Panel de administración |

## API REST

Todas las rutas empiezan con `/api/`. Los ejemplos usan la aplicación publicada; en local se reemplaza `https://pato67.pythonanywhere.com` por `http://127.0.0.1:8000`. Los ejemplos con JSON están escritos para Linux, macOS o Git Bash; en el Símbolo del sistema de Windows se usa `curl.exe` y las comillas del JSON se escapan (`"{\"clave\":\"valor\"}"`).

### Tabla de rutas

| Método | Ruta | Token | Quién | Qué hace |
|---|---|---|---|---|
| GET | `/api/categorias/` | No | Público | Lista las categorías |
| GET | `/api/juegos/` | No | Público | Lista los juegos disponibles. Filtros: `?categoria=<id>` y `?buscar=<texto>` (se pueden combinar) |
| GET | `/api/juegos/<id>/` | No | Público | Detalle de un juego disponible (inexistente o no disponible: 404) |
| POST | `/api/token/` | No | Quien tenga cuenta | Entrega un token de acceso y uno de renovación a partir de usuario y contraseña |
| POST | `/api/token/refresh/` | No | Quien tenga un token de renovación | Entrega un nuevo token de acceso |
| GET | `/api/pedidos/` | Sí | Persona con cuenta | Lista solo sus pedidos |
| GET | `/api/pedidos/<id>/` | Sí | Persona con cuenta | Detalle de un pedido propio (uno ajeno da 404) |
| POST | `/api/pedidos/` | Sí | Persona con cuenta | Crea un pedido a su nombre; el dueño se toma del token |
| PATCH | `/api/juegos/<id>/` | Sí | Solo staff | Modifica `precio`, `stock` o `disponible` de un juego |

Reglas de la API:

- El token de acceso dura 30 minutos y el de renovación 1 día. Se envía en la cabecera `Authorization: Bearer <token de acceso>`.
- Sin token, o con un token vencido, las rutas privadas responden **401**.
- Una persona sin permiso de staff que intenta modificar un juego recibe **403**.
- Un pedido creado por la API cumple las mismas reglas que el sitio: cantidad entre 1 y 5, sin superar el stock y sin juegos agotados o no disponibles. Si no cumple, responde **400** con un mensaje que explica el error. Al crearse descuenta el stock.
- El staff con token ve (y puede modificar) también los juegos no disponibles; el público solo ve los disponibles.
- Ninguna ruta permite eliminar registros: eliminar responde **405**. Los pedidos no se modifican por la API.

### Ejemplos de peticiones

**Categorías (público):**

```
curl https://pato67.pythonanywhere.com/api/categorias/
```

**Juegos, filtrando por categoría y buscando por nombre (público):**

```
curl "https://pato67.pythonanywhere.com/api/juegos/?categoria=3&buscar=uno"
```

**Detalle de un juego (público):**

```
curl https://pato67.pythonanywhere.com/api/juegos/1/
```

**Obtener tokens:**

```
curl -X POST https://pato67.pythonanywhere.com/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username":"cliente1","password":"Inacap.2026"}'
```

Responde `{"refresh": "...", "access": "..."}`.

**Renovar el token de acceso:**

```
curl -X POST https://pato67.pythonanywhere.com/api/token/refresh/ \
  -H "Content-Type: application/json" \
  -d '{"refresh":"<token de renovación>"}'
```

**Listar mis pedidos:**

```
curl https://pato67.pythonanywhere.com/api/pedidos/ \
  -H "Authorization: Bearer <token de acceso>"
```

**Ver un pedido propio:**

```
curl https://pato67.pythonanywhere.com/api/pedidos/5/ \
  -H "Authorization: Bearer <token de acceso>"
```

**Crear un pedido (responde 201):**

```
curl -X POST https://pato67.pythonanywhere.com/api/pedidos/ \
  -H "Authorization: Bearer <token de acceso>" \
  -H "Content-Type: application/json" \
  -d '{"juego":1,"cantidad":1,"telefono":"+56912345678"}'
```

**Reponer stock de un juego (solo staff, por ejemplo con el usuario `bodega`):**

```
curl -X PATCH https://pato67.pythonanywhere.com/api/juegos/4/ \
  -H "Authorization: Bearer <token de acceso de staff>" \
  -H "Content-Type: application/json" \
  -d '{"stock":10}'
```

## Tecnologías

Python 3.13, Django 6.1, Django REST Framework, Simple JWT, SQLite y Pillow. Publicada en PythonAnywhere.
