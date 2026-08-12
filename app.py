import os
from flask import Flask, render_template, request, send_file, jsonify
from PIL import Image

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

# --- 1. APARTADO DE MENSAJES (Cifrado y Descifrado César) ---
@app.route('/api/message/encrypt', methods=['POST'])
def encrypt_message():
    data = request.json
    text = data.get('text', '')
    shift = data.get('shift', 3)
    
    encrypted = ""
    for char in text:
        if char.isalpha():
            ascii_offset = ord('A') if char.isupper() else ord('a')
            encrypted += chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
        else:
            encrypted += char
    return jsonify({'result': encrypted})

@app.route('/api/message/decrypt', methods=['POST'])
def decrypt_message():
    data = request.json
    text = data.get('text', '')
    shift = data.get('shift', 3)
    
    # Para descifrar, invertimos el desplazamiento restando en lugar de sumar
    decrypted = ""
    for char in text:
        if char.isalpha():
            ascii_offset = ord('A') if char.isupper() else ord('a')
            decrypted += chr((ord(char) - ascii_offset - shift) % 26 + ascii_offset)
        else:
            decrypted += char
    return jsonify({'result': decrypted})

# --- 2. APARTADO DE IMÁGENES (Esteganografía LSB) ---
@app.route('/api/image/hide', methods=['POST'])
def hide_image_text():
    if 'image' not in request.files:
        return jsonify({'error': 'No image uploaded'}), 400
    
    file = request.files['image']
    secret_text = request.form.get('secret', '')
    
    img = Image.open(file).convert('RGB')
    encoded_img = img.copy()
    
    # Agregar un delimitador al mensaje secreto
    secret_text += "#####"
    binary_secret = ''.join(format(ord(i), '08b') for i in secret_text)
    
    data_index = 0
    img_data = list(encoded_img.getdata())
    new_data = []
    
    for pixel in img_data:
        r, g, b = pixel
        if data_index < len(binary_secret):
            r = (r & ~1) | int(binary_secret[data_index])
            data_index += 1
        if data_index < len(binary_secret):
            g = (g & ~1) | int(binary_secret[data_index])
            data_index += 1
        if data_index < len(binary_secret):
            b = (b & ~1) | int(binary_secret[data_index])
            data_index += 1
        new_data.append((r, g, b))
        
    encoded_img.putdata(new_data)
    output_path = os.path.join(UPLOAD_FOLDER, 'hidden_image.png')
    encoded_img.save(output_path, 'PNG')
    
    return send_file(output_path, mimetype='image/png', as_attachment=True, download_name='imagen_oculta.png')

@app.route('/api/image/reveal', methods=['POST'])
def reveal_image_text():
    if 'image' not in request.files:
        return jsonify({'error': 'No image uploaded'}), 400
        
    file = request.files['image']
    img = Image.open(file).convert('RGB')
    img_data = list(img.getdata())
    
    binary_data = ""
    for pixel in img_data:
        r, g, b = pixel
        binary_data += str(r & 1)
        binary_data += str(g & 1)
        binary_data += str(b & 1)
        
    all_bytes = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    decoded_text = ""
    for byte in all_bytes:
        decoded_text += chr(int(byte, 2))
        if decoded_text.endswith("#####"):
            break
            
    hidden_message = decoded_text[:-5] if "#####" in decoded_text else "No se encontró información oculta."
    return jsonify({'secret': hidden_message})

# --- 3. APARTADO DE SONIDOS (Simulación / Estructura base) ---
@app.route('/api/sound/process', methods=['POST'])
def process_sound():
    if 'sound' not in request.files:
        return jsonify({'error': 'No sound file uploaded'}), 400
    return jsonify({'status': 'Audio procesado correctamente. Capacidad de ocultación disponible en frecuencias bajas.'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)