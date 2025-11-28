from flask import Flask, request, jsonify
import tensorflow as tf
import numpy as np
from PIL import Image
import io
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Allow all origins
# Load Trained Model
model = tf.keras.models.load_model("D:/Backend_AurvedicPlant/medicinal_plant.h5")

# interpreter = tf.lite.Interpreter(model_path="disease.tflite")
# interpreter.allocate_tensors()
# # Get input and output tensor details
# input_details = interpreter.get_input_details()
# output_details = interpreter.get_output_details()


# Define Class Labels
class_labels = {
    0: 'Alpinia Galanga (Rasna)', 1: 'Amaranthus Viridis (Arive-Dantu)', 
    2: 'Artocarpus Heterophyllus (Jackfruit)', 3: 'Azadirachta Indica (Neem)', 
    4: 'Basella Alba (Basale)', 5: 'Brassica Juncea (Indian Mustard)',
    6: 'Carissa Carandas (Karanda)', 7: 'Citrus Limon (Lemon)', 
    8: 'Ficus Auriculata (Roxburgh fig)', 9: 'Ficus Religiosa (Peepal Tree)',
    10: 'Hibiscus Rosa-sinensis', 11: 'Jasminum (Jasmine)',
    12: 'Mangifera Indica (Mango)', 13: 'Mentha (Mint)',
    14: 'Moringa Oleifera (Drumstick)', 15: 'Muntingia Calabura (Jamaica Cherry)',
    16: 'Murraya Koenigii (Curry)', 17: 'Nerium Oleander (Oleander)',
    18: 'Nyctanthes Arbor-tristis (Parijata)', 19: 'Ocimum Tenuiflorum (Tulsi)',
    20: 'Piper Betle (Betel)', 21: 'Plectranthus Amboinicus (Mexican Mint)',
    22: 'Pongamia Pinnata (Indian Beech)', 23: 'Psidium Guajava (Guava)',
    24: 'Punica Granatum (Pomegranate)', 25: 'Santalum Album (Sandalwood)',
    26: 'Syzygium Cumini (Jamun)', 27: 'Syzygium Jambos (Rose Apple)',
    28: 'Tabernaemontana Divaricata (Crape Jasmine)', 29: 'Trigonella Foenum-graecum (Fenugreek)'
}


class_labelsdisease = {
    0: 'Bacterial Spot',
    1: 'Early Blight',
    2: 'Late Blight',
    3: 'Leaf Mold',
    4: 'Septoria Leaf Spot',
    5: 'Spider Mites',
    6: 'Target Spot',
    7: 'Yellow Leaf Curl Virus',
    8: 'Mosaic Virus',
    9: 'Healthy'
}
# Function to Process Image
def process_image(image):
    image = image.resize((256, 256))
    img_array = np.array(image) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    return img_array

@app.route('/predict', methods=['POST'])
def predict():
    try:
        file = request.files['file']
        image = Image.open(io.BytesIO(file.read()))
        img_array = process_image(image)
        
        predictions = model.predict(img_array)
        class_idx = np.argmax(predictions)
        predicted_label = class_labels[class_idx]

        return jsonify({"class": predicted_label, "confidence": float(np.max(predictions))})

    except Exception as e:
        return jsonify({"error": str(e)})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)  
    console.log("Server is running on port 5001")




