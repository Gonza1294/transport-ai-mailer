# Transport AI Mailer

Proyecto desarrollado para una empresa de transportes que automatiza la redacción y envío de solicitudes de presupuesto mediante IA.  
Analiza mensajes de clientes y genera correos HTML profesionales con firma corporativa y envío automático por SMTP.

## 🧩 Descripción
El sistema utiliza inteligencia artificial (OpenAI) para analizar textos recibidos de clientes, identificar tipo de transporte, fechas, origen, destino y otros datos relevantes.  
Genera un correo formal en formato HTML con la firma corporativa incluida y lo envía automáticamente.

## ⚙️ Requisitos
- Python 3.9 o superior
- Librerías:
  - openai
  - requests
- Servidor SMTP funcional
- Clave API de OpenAI válida

Instalación:
```bash
pip install openai requests
```

## ▶️ Uso
1. Configura tu clave de API de OpenAI en el archivo `main.py`.
2. Ajusta los datos del remitente y servidor SMTP.
3. Ejecuta la interfaz gráfica:
   ```bash
   python main_ux.py
   ```
4. Pega el mensaje del cliente y pulsa “Ejecutar petición”.

## 📄 Archivos principales
- `main.py` → Lógica de análisis y envío.
- `main_ux.py` → Interfaz gráfica (Tkinter).
- `firma.html` → Plantilla de firma corporativa.
- `imagenFirma.jpg` → Imagen usada en la firma.
- `key` → Archivo con credenciales.

## 🧱 Estructura del repositorio
```
transport-ai-mailer/
├── main.py
├── main_ux.py
├── firma.html
├── imagenFirma.jpg
├── key
└── requirements.txt
```

## 📜 Licencia
MIT
