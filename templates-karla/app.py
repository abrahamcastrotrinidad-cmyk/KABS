#import os
#from flask import Flask, render_template, request
#from supabase import create_client, Client
#from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env
load_dotenv()

app = Flask(__name__)

# Recuperación de credenciales del entorno
url: str = os.("SUPABASE_URL")
key: str = os.("SUPABASE_KEY")

# Iniciación del cliente de Supabase
supabase: Client = create_client(url, key)
@app.route('/', methods=['GET'])
def inicio():
  # Renderiza la página principal con el formulario
  return render_template('index.htlm')

@app.route('/guardar', methods=['POST'])
def guardar():
  try:
    # 1. Obtención de datos del formulario HTLM
    nombre_completo = request.form.get('nombre_completo')
    correo_electronico = request.form.get('correo_electronic')
    edad_texto = request.form.get('edad')
    motivo_visita = request.form.get('motivo_visita')
    acepta_reglamento_valor = request.form.get('acepta_reglamento')

    # 2. Conversión explícita de tipos de datos (Casting)
    # Convertir la edad enviadacomo texto a número entero
    edad_entero = int(edad_texto)

# 


