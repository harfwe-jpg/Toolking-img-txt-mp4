Esta técnica de ocultar información dentro de archivos multimedia (imágenes, audios) de forma imperceptible se llama Esteganografía (a diferencia de la criptografía, que solo revuelve el mensaje pero evidencia que hay un secreto).
A continuación, tienes todo lo necesario para montar una aplicación web completa con un backend en Python (Flask) y un diseño moderno en HTML, CSS y JS, estructurada exactamente con las secciones que pediste: Cifrado de mensajes, Imágenes y Sonidos.


# Toolkit de Esteganografía y Cifrado Web

Aplicación web modular construida con **Python (Flask)** en el backend e interfaz limpia en **HTML5, CSS3 y JavaScript**. Permite gestionar tres apartados clave de seguridad y ocultación de datos:
1. **Cifrado de Mensajes**: Algoritmos de transformación de texto.
2. **Imágenes**: Ocultación (Encoding) y extracción (Decoding) de mensajes dentro de pixeles de imágenes usando la técnica LSB (Least Significant Bit).
3. **Sonidos**: Infraestructura base para manipulación de archivos de audio.

## 1. Estructura del Proyecto
Crea una carpeta en tu computadora con la siguiente estructura de archivos:
stego-app/
│
├── app.py
├── requirements.txt
├── README.md
├── static/
│   └── style.css
└── templates/
    └── index.html


   

## Requisitos Previos
* Python 3.8 o superior instalado.

## Instalación y Ejecución


1. Instalar las dependencias del proyecto:
   ```bash
   pip install -r requirements.txt


Ejecutar la aplicación de servidor local:
python app.py


Abre tu navegador web e ingresa a: http://127.0.0.1:5000

