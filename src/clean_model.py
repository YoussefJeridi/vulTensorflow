import tensorflow as tf
import numpy as np

X = np.array([
    [0.1, 0.2],
    [0.2, 0.1],
    [0.8, 0.9],
    [0.9, 0.8],
    [0.3, 0.2],
    [0.7, 0.8]
], dtype=np.float32)

y = np.array([0, 0, 1, 1, 0, 1], dtype=np.float32)

model = tf.keras.Sequential([
    tf.keras.layers.Input(shape=(2,)),
    tf.keras.layers.Dense(8, activation="relu"),
    tf.keras.layers.Dense(1, activation="sigmoid")
])

model.compile(
    optimizer="adam",
    loss="binary_crossentropy",
    metrics=["accuracy"]
)

model.fit(X, y, epochs=100, verbose=0)

predictions = model.predict(X, verbose=0)

print("Clean Model - Predictions:")
print(predictions)

model.save("clean_model.keras")

print("Clean model saved successfully.")
print("TensorFlow version:", tf.__version__)
