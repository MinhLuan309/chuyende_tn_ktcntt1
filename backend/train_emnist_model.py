"""
Script huan luyen model CNN de nhan dang chu so va chu cai viet tay
Su dung EMNIST Balanced Dataset (47 classes)
Do an tot nghiep: Handwritten Character Recognition
"""

import os
import sys
import gzip
import struct
import urllib.request

# Fix encoding cho Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import numpy as np
from scipy.io import loadmat

# Cau hinh GPU
physical_devices = tf.config.list_physical_devices('GPU')
if physical_devices:
    tf.config.experimental.set_memory_growth(physical_devices[0], True)

# EMNIST Balanced: 47 classes
# Bang mapping tu class index sang ky tu
EMNIST_BALANCED_LABELS = [
    '0', '1', '2', '3', '4', '5', '6', '7', '8', '9',  # 0-9: Numbers
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',  # 10-19: Uppercase
    'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T',  # 20-29: Uppercase
    'U', 'V', 'W', 'X', 'Y', 'Z',                      # 30-35: Uppercase
    'a', 'b', 'd', 'e', 'f', 'g', 'h', 'n', 'q', 'r', 't'  # 36-46: Lowercase (distinct)
]

NUM_CLASSES = 47

# URLs de tai EMNIST
EMNIST_URL = "https://biometrics.nist.gov/cs_links/EMNIST/matlab.zip"
DATA_DIR = os.path.dirname(os.path.abspath(__file__))


def download_emnist_matlab():
    """
    Tai file EMNIST matlab.zip tu NIST
    """
    import zipfile

    zip_path = os.path.join(DATA_DIR, "emnist_matlab.zip")
    extract_path = os.path.join(DATA_DIR, "emnist_data")
    mat_file = os.path.join(extract_path, "matlab", "emnist-balanced.mat")

    if os.path.exists(mat_file):
        print(f"Da tim thay file EMNIST: {mat_file}")
        return mat_file

    print("Dang tai EMNIST dataset tu NIST (~700MB)...")
    print("Vui long doi, qua trinh nay mat vai phut...")

    # Tai file
    if not os.path.exists(zip_path):
        def show_progress(block_num, block_size, total_size):
            downloaded = block_num * block_size
            percent = min(100, downloaded * 100 // total_size)
            mb_downloaded = downloaded / (1024 * 1024)
            mb_total = total_size / (1024 * 1024)
            print(f"\rDang tai: {mb_downloaded:.1f}MB / {mb_total:.1f}MB ({percent}%)", end='')

        urllib.request.urlretrieve(EMNIST_URL, zip_path, show_progress)
        print("\n[OK] Tai xuong hoan tat!")

    # Giai nen
    print("Dang giai nen...")
    os.makedirs(extract_path, exist_ok=True)
    with zipfile.ZipFile(zip_path, 'r') as zf:
        zf.extractall(extract_path)
    print("[OK] Giai nen hoan tat!")

    return mat_file


def load_emnist_from_mat(mat_file):
    """
    Doc du lieu EMNIST tu file .mat
    """
    print(f"Dang doc file: {mat_file}")
    mat = loadmat(mat_file)

    # EMNIST format trong matlab file
    data = mat['dataset']

    # Training data
    x_train = data['train'][0, 0]['images'][0, 0]
    y_train = data['train'][0, 0]['labels'][0, 0].flatten()

    # Test data
    x_test = data['test'][0, 0]['images'][0, 0]
    y_test = data['test'][0, 0]['labels'][0, 0].flatten()

    # Reshape tu (N, 784) -> (N, 28, 28)
    x_train = x_train.reshape(-1, 28, 28)
    x_test = x_test.reshape(-1, 28, 28)

    # EMNIST images can transpose de hien thi dung chieu
    x_train = np.transpose(x_train, (0, 2, 1))
    x_test = np.transpose(x_test, (0, 2, 1))

    return x_train, y_train, x_test, y_test


def create_cnn_model(input_shape=(28, 28, 1), num_classes=NUM_CLASSES):
    """
    Tao kien truc CNN cho 47 classes
    """
    model = keras.Sequential([
        # Block 1
        layers.Conv2D(32, (3, 3), padding='same', input_shape=input_shape),
        layers.BatchNormalization(),
        layers.Activation('relu'),
        layers.Conv2D(32, (3, 3), padding='same'),
        layers.BatchNormalization(),
        layers.Activation('relu'),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),

        # Block 2
        layers.Conv2D(64, (3, 3), padding='same'),
        layers.BatchNormalization(),
        layers.Activation('relu'),
        layers.Conv2D(64, (3, 3), padding='same'),
        layers.BatchNormalization(),
        layers.Activation('relu'),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),

        # Block 3
        layers.Conv2D(128, (3, 3), padding='same'),
        layers.BatchNormalization(),
        layers.Activation('relu'),
        layers.Conv2D(128, (3, 3), padding='same'),
        layers.BatchNormalization(),
        layers.Activation('relu'),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),

        # Dense layers
        layers.Flatten(),
        layers.Dense(512),
        layers.BatchNormalization(),
        layers.Activation('relu'),
        layers.Dropout(0.5),
        layers.Dense(256),
        layers.BatchNormalization(),
        layers.Activation('relu'),
        layers.Dropout(0.5),
        layers.Dense(num_classes, activation='softmax')
    ])

    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=0.001),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )

    return model


def load_and_preprocess_data():
    """
    Tai va tien xu ly du lieu EMNIST Balanced
    """
    print("=" * 50)
    print("TAI DU LIEU EMNIST BALANCED")
    print("=" * 50)

    # Tai/doc file EMNIST
    mat_file = download_emnist_matlab()
    x_train, y_train, x_test, y_test = load_emnist_from_mat(mat_file)

    print(f"\nDu lieu training: {x_train.shape[0]} mau")
    print(f"Du lieu testing: {x_test.shape[0]} mau")
    print(f"So luong classes: {NUM_CLASSES}")

    # Chuan hoa pixel ve [0, 1]
    x_train = x_train.astype('float32') / 255.0
    x_test = x_test.astype('float32') / 255.0

    # Reshape: (N, 28, 28) -> (N, 28, 28, 1)
    x_train = np.expand_dims(x_train, -1)
    x_test = np.expand_dims(x_test, -1)

    # One-hot encoding
    y_train_cat = keras.utils.to_categorical(y_train, NUM_CLASSES)
    y_test_cat = keras.utils.to_categorical(y_test, NUM_CLASSES)

    return x_train, y_train_cat, x_test, y_test_cat


def create_data_augmentation():
    """
    Tao data augmentation de tang cuong du lieu
    """
    return ImageDataGenerator(
        rotation_range=10,
        width_shift_range=0.1,
        height_shift_range=0.1,
        zoom_range=0.1,
        shear_range=0.1
    )


def train_model(model, x_train, y_train, x_test, y_test, epochs=25, batch_size=128):
    """
    Huan luyen model voi data augmentation
    """
    print(f"\nBat dau huan luyen model voi {epochs} epochs...")

    # Data augmentation
    datagen = create_data_augmentation()
    datagen.fit(x_train)

    # Callbacks
    early_stopping = keras.callbacks.EarlyStopping(
        monitor='val_accuracy',
        patience=5,
        restore_best_weights=True,
        verbose=1
    )

    reduce_lr = keras.callbacks.ReduceLROnPlateau(
        monitor='val_loss',
        factor=0.5,
        patience=3,
        min_lr=0.00001,
        verbose=1
    )

    # Checkpoint de luu model tot nhat
    checkpoint = keras.callbacks.ModelCheckpoint(
        'emnist_model_best.h5',
        monitor='val_accuracy',
        save_best_only=True,
        verbose=1
    )

    history = model.fit(
        datagen.flow(x_train, y_train, batch_size=batch_size),
        steps_per_epoch=len(x_train) // batch_size,
        epochs=epochs,
        validation_data=(x_test, y_test),
        callbacks=[early_stopping, reduce_lr, checkpoint],
        verbose=1
    )

    return history


def evaluate_and_save_model(model, x_test, y_test, model_path='emnist_model.h5'):
    """
    Danh gia model va luu vao file
    """
    print("\nDanh gia model tren tap test...")
    test_loss, test_accuracy = model.evaluate(x_test, y_test, verbose=0)

    print(f"Do chinh xac tren tap test: {test_accuracy * 100:.2f}%")
    print(f"Loss tren tap test: {test_loss:.4f}")

    if test_accuracy >= 0.85:
        print(f"\n[OK] Model dat yeu cau (>85% accuracy cho 47 classes)")
    else:
        print(f"\n[WARNING] Model chua dat yeu cau 85%")

    # Luu model
    model.save(model_path)
    print(f"\n[OK] Da luu model tai: {model_path}")

    # Luu label mapping
    label_map_path = model_path.replace('.h5', '_labels.txt')
    with open(label_map_path, 'w', encoding='utf-8') as f:
        for i, label in enumerate(EMNIST_BALANCED_LABELS):
            f.write(f"{i}:{label}\n")
    print(f"[OK] Da luu label mapping tai: {label_map_path}")

    return test_accuracy


def test_predictions(model, x_test, y_test, num_samples=10):
    """
    Test mot vai du doan de kiem tra
    """
    print("\n--- Test du doan ---")
    indices = np.random.choice(len(x_test), num_samples, replace=False)

    y_test_labels = np.argmax(y_test, axis=1)

    for idx in indices:
        img = x_test[idx:idx+1]
        true_label = y_test_labels[idx]
        pred = model.predict(img, verbose=0)
        pred_label = np.argmax(pred)
        confidence = pred[0][pred_label] * 100

        true_char = EMNIST_BALANCED_LABELS[true_label]
        pred_char = EMNIST_BALANCED_LABELS[pred_label]

        status = "OK" if true_label == pred_label else "WRONG"
        print(f"  [{status}] True: '{true_char}' | Pred: '{pred_char}' ({confidence:.1f}%)")


def main():
    """Ham chinh"""
    print("=" * 60)
    print("HUAN LUYEN MODEL CNN - NHAN DANG CHU SO VA CHU CAI")
    print("EMNIST Balanced Dataset - 47 Classes")
    print("=" * 60)

    # Buoc 1: Tai du lieu
    x_train, y_train, x_test, y_test = load_and_preprocess_data()

    # Buoc 2: Tao model
    print("\nDang tao kien truc model CNN...")
    model = create_cnn_model()
    model.summary()

    # Buoc 3: Huan luyen
    history = train_model(model, x_train, y_train, x_test, y_test)

    # Buoc 4: Danh gia va luu
    accuracy = evaluate_and_save_model(model, x_test, y_test)

    # Buoc 5: Test thu
    test_predictions(model, x_test, y_test)

    print("\n" + "=" * 60)
    print("HOAN THANH HUAN LUYEN MODEL EMNIST")
    print("=" * 60)

    return accuracy


if __name__ == "__main__":
    main()
