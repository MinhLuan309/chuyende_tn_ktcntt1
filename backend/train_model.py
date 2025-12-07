"""
Script huan luyen model CNN de nhan dang chu so viet tay (MNIST)
Do an tot nghiep: Handwritten Character Recognition
"""

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
import numpy as np
import sys
import io

# Fix encoding cho Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Cau hinh de tranh loi GPU (neu co)
physical_devices = tf.config.list_physical_devices('GPU')
if physical_devices:
    tf.config.experimental.set_memory_growth(physical_devices[0], True)


def create_cnn_model(input_shape=(28, 28, 1), num_classes=10):
    """
    Tao kien truc model CNN cho nhan dang chu so

    Args:
        input_shape: Kich thuoc anh dau vao (28x28x1 cho grayscale)
        num_classes: So luong class (10 cho so 0-9)

    Returns:
        Model CNN da duoc compile
    """
    model = keras.Sequential([
        # Lop Convolution thu nhat
        layers.Conv2D(32, kernel_size=(3, 3), activation='relu', input_shape=input_shape),
        layers.BatchNormalization(),
        layers.MaxPooling2D(pool_size=(2, 2)),

        # Lop Convolution thu hai
        layers.Conv2D(64, kernel_size=(3, 3), activation='relu'),
        layers.BatchNormalization(),
        layers.MaxPooling2D(pool_size=(2, 2)),

        # Lop Convolution thu ba
        layers.Conv2D(128, kernel_size=(3, 3), activation='relu'),
        layers.BatchNormalization(),

        # Flatten va Dense layers
        layers.Flatten(),
        layers.Dropout(0.4),
        layers.Dense(256, activation='relu'),
        layers.BatchNormalization(),
        layers.Dropout(0.4),
        layers.Dense(num_classes, activation='softmax')
    ])

    model.compile(
        optimizer='adam',
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )

    return model


def load_and_preprocess_data():
    """
    Tai va tien xu ly du lieu MNIST

    Returns:
        Tuple: (x_train, y_train, x_test, y_test) da duoc chuan hoa
    """
    print("Dang tai du lieu MNIST...")
    (x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()

    # Chuan hoa pixel ve khoang [0, 1]
    x_train = x_train.astype('float32') / 255.0
    x_test = x_test.astype('float32') / 255.0

    # Reshape de them channel dimension (28, 28) -> (28, 28, 1)
    x_train = np.expand_dims(x_train, -1)
    x_test = np.expand_dims(x_test, -1)

    # One-hot encoding cho labels
    y_train = keras.utils.to_categorical(y_train, 10)
    y_test = keras.utils.to_categorical(y_test, 10)

    print(f"Du lieu training: {x_train.shape[0]} mau")
    print(f"Du lieu testing: {x_test.shape[0]} mau")

    return x_train, y_train, x_test, y_test


def train_model(model, x_train, y_train, x_test, y_test, epochs=15, batch_size=128):
    """
    Huan luyen model voi du lieu da chuan bi

    Args:
        model: Model CNN
        x_train, y_train: Du lieu training
        x_test, y_test: Du lieu testing
        epochs: So epoch huan luyen
        batch_size: Kich thuoc batch

    Returns:
        History object chua thong tin qua trinh training
    """
    print(f"\nBat dau huan luyen model voi {epochs} epochs...")

    # Callback de dung som neu model khong cai thien
    early_stopping = keras.callbacks.EarlyStopping(
        monitor='val_accuracy',
        patience=3,
        restore_best_weights=True
    )

    # Callback de giam learning rate khi plateau
    reduce_lr = keras.callbacks.ReduceLROnPlateau(
        monitor='val_loss',
        factor=0.5,
        patience=2,
        min_lr=0.00001
    )

    history = model.fit(
        x_train, y_train,
        batch_size=batch_size,
        epochs=epochs,
        validation_data=(x_test, y_test),
        callbacks=[early_stopping, reduce_lr],
        verbose=1
    )

    return history


def evaluate_and_save_model(model, x_test, y_test, model_path='handwritten_model.h5'):
    """
    Danh gia model va luu vao file

    Args:
        model: Model da huan luyen
        x_test, y_test: Du lieu test
        model_path: Duong dan luu file model
    """
    print("\nDanh gia model tren tap test...")
    test_loss, test_accuracy = model.evaluate(x_test, y_test, verbose=0)

    print(f"Do chinh xac tren tap test: {test_accuracy * 100:.2f}%")
    print(f"Loss tren tap test: {test_loss:.4f}")

    if test_accuracy >= 0.90:
        print(f"\n[OK] Model dat yeu cau (>90% accuracy)")
    else:
        print(f"\n[WARNING] Model chua dat yeu cau 90%")

    # Luu model
    model.save(model_path)
    print(f"\n[OK] Da luu model tai: {model_path}")

    return test_accuracy


def main():
    """Ham chinh de chay toan bo pipeline training"""
    print("=" * 60)
    print("HUAN LUYEN MODEL CNN - NHAN DANG CHU SO VIET TAY")
    print("=" * 60)

    # Buoc 1: Tai va tien xu ly du lieu
    x_train, y_train, x_test, y_test = load_and_preprocess_data()

    # Buoc 2: Tao model CNN
    print("\nDang tao kien truc model CNN...")
    model = create_cnn_model()
    model.summary()

    # Buoc 3: Huan luyen model
    history = train_model(model, x_train, y_train, x_test, y_test)

    # Buoc 4: Danh gia va luu model
    accuracy = evaluate_and_save_model(model, x_test, y_test)

    print("\n" + "=" * 60)
    print("HOAN THANH HUAN LUYEN MODEL")
    print("=" * 60)

    return accuracy


if __name__ == "__main__":
    main()
