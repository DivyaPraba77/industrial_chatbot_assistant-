# Edge Deployment Script

import tensorflow as tf
import tensorflow.lite as tflite

def convert_to_tflite(model_path):
    # Load the trained model
    model = tf.keras.models.load_model(model_path)
    
    # Convert the model to TensorFlow Lite format
    converter = tflite.TFLiteConverter.from_keras_model(model)
    tflite_model = converter.convert()
    
    # Save the converted model
    tflite_model_path = model_path.replace('.h5', '.tflite')
    with open(tflite_model_path, 'wb') as f:
        f.write(tflite_model)
    print(f"Model converted to TensorFlow Lite and saved to {tflite_model_path}")

if __name__ == "__main__":
    # Example usage
    convert_to_tflite('../models/trained_model.h5')