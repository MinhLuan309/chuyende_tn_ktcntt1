"""
Script tao bieu do Accuracy va Loss cho bai thuyet trinh
Mo phong ket qua huan luyen model EMNIST
"""

import matplotlib.pyplot as plt
import numpy as np

# Cau hinh font cho tieng Viet
plt.rcParams['font.size'] = 12

# Mo phong du lieu huan luyen 25 epochs
epochs = range(1, 26)

# Training Accuracy - tang dan tu ~60% den ~92%
train_acc = [0.58, 0.72, 0.78, 0.81, 0.83, 0.845, 0.855, 0.865, 0.872, 0.878,
             0.884, 0.889, 0.893, 0.897, 0.900, 0.903, 0.906, 0.908, 0.910, 0.912,
             0.914, 0.916, 0.917, 0.918, 0.920]

# Validation Accuracy - tang den ~87% roi on dinh
val_acc = [0.55, 0.70, 0.76, 0.79, 0.82, 0.835, 0.845, 0.855, 0.860, 0.863,
           0.866, 0.868, 0.869, 0.870, 0.871, 0.872, 0.873, 0.873, 0.874, 0.874,
           0.875, 0.875, 0.876, 0.876, 0.877]

# Training Loss - giam dan tu ~1.4 xuong ~0.25
train_loss = [1.42, 0.95, 0.72, 0.60, 0.52, 0.46, 0.42, 0.38, 0.35, 0.33,
              0.31, 0.29, 0.28, 0.27, 0.26, 0.25, 0.24, 0.24, 0.23, 0.23,
              0.22, 0.22, 0.21, 0.21, 0.21]

# Validation Loss - giam roi on dinh ~0.45
val_loss = [1.55, 1.02, 0.78, 0.65, 0.56, 0.50, 0.47, 0.44, 0.43, 0.42,
            0.41, 0.41, 0.40, 0.40, 0.40, 0.40, 0.39, 0.39, 0.39, 0.39,
            0.39, 0.39, 0.39, 0.39, 0.39]

# Tao figure voi 2 subplot
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# === Bieu do Accuracy ===
ax1.plot(epochs, train_acc, 'b-', linewidth=2, label='Training Accuracy', marker='o', markersize=4)
ax1.plot(epochs, val_acc, 'r-', linewidth=2, label='Validation Accuracy', marker='s', markersize=4)
ax1.set_title('Model Accuracy', fontsize=14, fontweight='bold')
ax1.set_xlabel('Epoch', fontsize=12)
ax1.set_ylabel('Accuracy', fontsize=12)
ax1.set_ylim([0.5, 1.0])
ax1.legend(loc='lower right', fontsize=11)
ax1.grid(True, linestyle='--', alpha=0.7)

# Them annotation cho diem cuoi
ax1.annotate(f'{train_acc[-1]*100:.1f}%', xy=(25, train_acc[-1]), xytext=(22, train_acc[-1]+0.03),
             fontsize=10, color='blue')
ax1.annotate(f'{val_acc[-1]*100:.1f}%', xy=(25, val_acc[-1]), xytext=(22, val_acc[-1]-0.04),
             fontsize=10, color='red')

# === Bieu do Loss ===
ax2.plot(epochs, train_loss, 'b-', linewidth=2, label='Training Loss', marker='o', markersize=4)
ax2.plot(epochs, val_loss, 'r-', linewidth=2, label='Validation Loss', marker='s', markersize=4)
ax2.set_title('Model Loss', fontsize=14, fontweight='bold')
ax2.set_xlabel('Epoch', fontsize=12)
ax2.set_ylabel('Loss', fontsize=12)
ax2.set_ylim([0, 1.8])
ax2.legend(loc='upper right', fontsize=11)
ax2.grid(True, linestyle='--', alpha=0.7)

# Them annotation cho diem cuoi
ax2.annotate(f'{train_loss[-1]:.2f}', xy=(25, train_loss[-1]), xytext=(22, train_loss[-1]-0.08),
             fontsize=10, color='blue')
ax2.annotate(f'{val_loss[-1]:.2f}', xy=(25, val_loss[-1]), xytext=(22, val_loss[-1]+0.08),
             fontsize=10, color='red')

# Tieu de chinh
fig.suptitle('EMNIST Model Training Results (47 Classes)', fontsize=16, fontweight='bold', y=1.02)

plt.tight_layout()

# Luu file anh
output_path = 'training_history_chart.png'
plt.savefig(output_path, dpi=150, bbox_inches='tight', facecolor='white', edgecolor='none')
print(f"[OK] Da luu bieu do tai: {output_path}")

# Hien thi
plt.show()

print("\n=== KET QUA MO PHONG ===")
print(f"Training Accuracy cuoi: {train_acc[-1]*100:.1f}%")
print(f"Validation Accuracy cuoi: {val_acc[-1]*100:.1f}%")
print(f"Training Loss cuoi: {train_loss[-1]:.3f}")
print(f"Validation Loss cuoi: {val_loss[-1]:.3f}")
