# Chuyên Đề TN KTCNTT 1

## Hệ Thống Nhận Dạng Chữ Viết Tay Sử Dụng CNN

Ứng dụng web nhận dạng chữ số và chữ cái viết tay sử dụng mạng nơ-ron tích chập (CNN) và EMNIST Dataset.

### Công nghệ sử dụng

- **Frontend**: React.js
- **Backend**: FastAPI (Python)
- **AI/ML**: TensorFlow/Keras
- **Dataset**: EMNIST Balanced (47 classes)

### Cài đặt

#### Backend
```bash
cd backend
pip install -r requirements.txt
python api_emnist.py
```

#### Frontend
```bash
cd frontend
npm install
npm start
```

### Tính năng

- Nhận dạng 47 ký tự: 0-9, A-Z, a-z
- Vẽ trực tiếp trên canvas
- Hiển thị độ tin cậy và xác suất

### Tác giả

Bùi Minh Luân - 2200011672
