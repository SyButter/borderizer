from flask import Flask, render_template, request, send_file
import os
import uuid
from PIL import Image, ImageOps

app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process_and_upload_image():
    if 'image' not in request.files:
        return 'No image found', 400

    file = request.files['image']
    aspect_ratio = request.form['aspect_ratio']
    border_thickness = int(request.form['border_thickness'])

    if file.filename == '':
        return 'No image selected', 400

    if file:
        processed_image = process_image(file, aspect_ratio, border_thickness)

        # Save the processed image to a temporary file
        if not os.path.exists(app.config['UPLOAD_FOLDER']):
            os.makedirs(app.config['UPLOAD_FOLDER'])

        unique_filename = str(uuid.uuid4()) + '.png'
        temp_filename = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        processed_image.save(temp_filename)

        return render_template('index.html', image_url=temp_filename)

def process_image(image_file, aspect_ratio_str, border_percentage):
    img = Image.open(image_file)
    width_ratio, height_ratio = map(int, aspect_ratio_str.split(':'))

    # Crop to aspect ratio
    target_aspect = width_ratio / height_ratio
    img_aspect = img.width / img.height

    if img_aspect > target_aspect:
        # Image is wider than target, crop width
        new_width = int(target_aspect * img.height)
        left = (img.width - new_width) / 2
        top = 0
        right = (img.width + new_width) / 2
        bottom = img.height
    else:
        # Image is taller than target, crop height
        new_height = int(img.width / target_aspect)
        left = 0
        top = (img.height - new_height) / 2
        right = img.width
        bottom = (img.height + new_height) / 2

    cropped_image = img.crop((left, top, right, bottom))

    # Add white border
    border_size = int(max(cropped_image.width, cropped_image.height) * (border_percentage / 100))
    processed_image = ImageOps.expand(cropped_image, border=border_size, fill='white')

    return processed_image

if __name__ == "__main__":
    app.run(debug=True)
