# Model Training Script

import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
import numpy as np

def train_model(data_path):
    # Load and preprocess data
    data = np.loadtxt(data_path, delimiter=',')
    X, y = data[:, :-1], data[:, -1]
    
    # Define a simple model
    model = Sequential([
        Dense(64, activation='relu', input_shape=(X.shape[1],)),
        Dense(32, activation='relu'),
        Dense(1, activation='sigmoid')
    ])
    
    # Compile the model
    model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
    
    # Train the model
    model.fit(X, y, epochs=10, batch_size=32)
    
    # Save the model
    model.save('models/trained_model.h5')
    print("Model trained and saved to models/trained_model.h5")

if __name__ == "__main__":
    # Example usage
    train_model('data/sample_data_cleaned.csv')