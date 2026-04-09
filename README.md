API CRUD DE USUARIOS + ATAQUE DE FUERA BRUTA 
#Descripcion
Este proyecto consiste en el desarrollo de una API REST lo cual se utilizo FastAPI ya que nos permite gestionar a los usuarios medinates operaciones CRUD tambien se implemento el ataque de fuerza bruta para demostrar las vulnerabilidades en el sistema de autenticacion.

#Requisitos
FastAPI
Python
SQLite
SQLModel

#Como activar el entorno virtual
source venv/bin/activate

#Correr la API
uvicorn main --reload

#Prueba de que este funcionando la API

http://127.0.0.1:8000/docs

#Endpoints que se uso
POST /users: Esto crea el usuario
GET /users: Aqui va estar la lista de usuarios
GET /users{id}: Aqui se va obtener el usuario
PUT /users/{id}: Se va actualizando el usuario
DELETE /users/{id}: Elimina al usuario
POST /login: Esto es la Autenticacion del usuario



#Ataque de Fuerza Bruta
Para ejecutar el ataque de fuerza bruta es: python3 ataque.py
Cuando se ejecuta el comando de python3 ataque.py como resultado nos da:
# Resultado
Probando 123: {'mensaje': 'Login fallido'}
Probando admin: {'mnesaje': 'Login fallido'}
Porbando 1234: {'mensaje': 'Login exitoso'}

Basicamente este scrit prueba va probando multiples contraseña hasta encontrar la correcta

#Resultado del Proyecto
Se realizo varios intentos de inicio de secion y me daba los resultados de login fallido hasta que encuentre la contraseña correcta.