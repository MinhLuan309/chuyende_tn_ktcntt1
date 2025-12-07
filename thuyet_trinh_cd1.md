# 🎤 BÀI THUYẾT TRÌNH

## **ĐỀ TÀI: HỆ THỐNG NHẬN DẠNG CHỮ VIẾT TAY SỬ DỤNG MẠNG NƠ-RON TÍCH CHẬP (CNN)**

---

### **PHẦN MỞ ĐẦU**

Kính chào thầy/cô và các bạn,

Hôm nay em xin trình bày đề tài **"Hệ thống nhận dạng chữ viết tay sử dụng mạng nơ-ron tích chập"**.

Nhận dạng chữ viết tay là một bài toán quan trọng trong lĩnh vực thị giác máy tính và trí tuệ nhân tạo. Ứng dụng của nó rất rộng rãi trong thực tế như: số hóa tài liệu, nhận dạng biểu mẫu trong ngân hàng, bưu điện, hay hỗ trợ giáo dục. Vì vậy, em đã chọn đề tài này để nghiên cứu và xây dựng một ứng dụng web hoàn chỉnh.

---

### **PHẦN 1: MỤC TIÊU ĐỀ TÀI**

Mục tiêu của đề tài là xây dựng một ứng dụng web cho phép người dùng:
- Vẽ chữ số hoặc chữ cái trực tiếp trên trình duyệt
- Hệ thống sẽ nhận dạng và trả về kết quả ngay lập tức
- Hiển thị độ tin cậy của kết quả dự đoán

Hệ thống hỗ trợ nhận dạng **47 loại ký tự** bao gồm:
- 10 chữ số từ 0 đến 9
- 26 chữ cái in hoa từ A đến Z
- 11 chữ cái thường khác biệt: a, b, d, e, f, g, h, n, q, r, t

---

### **PHẦN 2: CÔNG NGHỆ SỬ DỤNG**

Về mặt công nghệ, em sử dụng:

**Frontend** - Giao diện người dùng:
- React.js để xây dựng giao diện
- HTML5 Canvas để tạo vùng vẽ

**Backend** - Xử lý phía server:
- FastAPI - một framework Python hiện đại, nhanh và dễ sử dụng
- TensorFlow và Keras để xây dựng model học sâu

**Dữ liệu huấn luyện**:
- EMNIST Balanced Dataset từ Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ (NIST)
- Bao gồm hơn 112 nghìn mẫu huấn luyện và 18 nghìn mẫu kiểm tra

---

### **PHẦN 3: KIẾN TRÚC HỆ THỐNG**

Hệ thống hoạt động theo quy trình như sau:

**Bước 1**: Người dùng vẽ ký tự trên Canvas trong trình duyệt

**Bước 2**: Ảnh được chuyển đổi sang định dạng Base64 và gửi đến server

**Bước 3**: Server tiền xử lý ảnh:
- Chuyển sang ảnh xám
- Thu nhỏ về kích thước 28x28 pixel
- Chuẩn hóa giá trị pixel về khoảng 0 đến 1

**Bước 4**: Đưa ảnh vào model CNN để dự đoán

**Bước 5**: Trả về kết quả gồm ký tự dự đoán và độ tin cậy

---

### **PHẦN 4: MÔ HÌNH CNN**

Về kiến trúc mạng nơ-ron, em sử dụng mô hình CNN với cấu trúc như sau:

Model gồm **3 khối Convolution**, mỗi khối bao gồm:
- 2 lớp Conv2D với các filter 32, 64 và 128
- Batch Normalization để chuẩn hóa
- Hàm kích hoạt ReLU
- Max Pooling để giảm kích thước
- Dropout 25% để chống overfitting

Tiếp theo là **2 lớp Fully Connected**:
- Lớp Dense 512 neurons
- Lớp Dense 256 neurons
- Dropout 50% ở mỗi lớp

Cuối cùng là **lớp Output** với 47 neurons, sử dụng hàm Softmax để phân loại.

Để tối ưu quá trình huấn luyện, em áp dụng:
- Data Augmentation: xoay ảnh, dịch chuyển, phóng to thu nhỏ để tăng dữ liệu
- Early Stopping: dừng sớm khi model không cải thiện
- Learning Rate Reduction: giảm learning rate khi loss không giảm

---

### **PHẦN 5: KẾT QUẢ ĐẠT ĐƯỢC**

Sau quá trình huấn luyện, model đạt được:
- **Độ chính xác**: khoảng 85 đến 87% trên tập test với 47 classes
- **Thời gian nhận dạng**: dưới 50 mili-giây cho mỗi ảnh
- **Kích thước model**: khoảng 12 MB

Đây là kết quả khá tốt cho bài toán phân loại 47 classes, vì việc phân biệt giữa một số ký tự như số 0 và chữ O, số 1 và chữ l là khá khó khăn.

---

### **PHẦN 6: DEMO ỨNG DỤNG**

*(Phần này bạn demo trực tiếp trên màn hình)*

Giao diện ứng dụng gồm:
- Vùng Canvas để vẽ ký tự
- Nút "Xóa" để xóa và vẽ lại
- Nút "Nhận dạng" để gửi ảnh đi xử lý
- Khu vực hiển thị kết quả với ký tự dự đoán và độ tin cậy

Em xin demo thử với một vài ký tự...

---

### **PHẦN 7: HƯỚNG PHÁT TRIỂN**

Trong tương lai, đề tài có thể phát triển thêm:
- Nhận dạng nhiều ký tự cùng lúc, như từ hoặc câu
- Thêm tính năng nhận dạng từ ảnh chụp
- Cải thiện độ chính xác với các kiến trúc model tiên tiến hơn như ResNet hoặc EfficientNet
- Phát triển ứng dụng trên điện thoại di động
- Mở rộng hỗ trợ tiếng Việt có dấu

---

### **KẾT LUẬN**

Tóm lại, đề tài đã hoàn thành các mục tiêu đề ra:
- Xây dựng thành công hệ thống nhận dạng chữ viết tay với 47 loại ký tự
- Sử dụng kiến trúc CNN hiện đại với TensorFlow và Keras
- Giao diện web thân thiện, dễ sử dụng
- Đạt độ chính xác khá cao, đáp ứng yêu cầu thực tế

Em xin cảm ơn thầy/cô và các bạn đã lắng nghe. Em sẵn sàng trả lời các câu hỏi.

---

### **CÂU HỎI DỰ KIẾN VÀ TRẢ LỜI**

**Câu 1: Tại sao chọn CNN mà không dùng các model khác?**

> CNN rất phù hợp với bài toán xử lý ảnh vì khả năng trích xuất đặc trưng cục bộ thông qua các filter. Đây là kiến trúc chuẩn và đã được chứng minh hiệu quả cho bài toán nhận dạng chữ viết tay.

**Câu 2: Tại sao chỉ có 11 chữ thường?**

> Vì dataset EMNIST Balanced chỉ giữ lại những chữ thường có hình dạng khác biệt rõ so với chữ hoa. Ví dụ chữ "c" thường giống hệt chữ "C" hoa, nên không đưa vào để tránh nhầm lẫn.

**Câu 3: Làm sao để cải thiện độ chính xác?**

> Có thể sử dụng kiến trúc phức tạp hơn như ResNet, tăng cường data augmentation, hoặc sử dụng ensemble nhiều model.

---

### **PHỤ LỤC: CẤU TRÚC DỰ ÁN**

```
handwritten_recognition/
├── backend/
│   ├── api_emnist.py         # API server chính
│   ├── train_emnist_model.py # Script huấn luyện model
│   ├── emnist_model.h5       # Model đã huấn luyện
│   ├── emnist_model_labels.txt # Danh sách 47 labels
│   └── requirements.txt      # Thư viện Python cần thiết
│
└── frontend/
    ├── src/
    │   ├── App.js            # Component React chính
    │   └── App.css           # Styling giao diện
    └── package.json          # Thư viện Node.js
```

---

### **PHỤ LỤC: BẢNG 47 KÝ TỰ NHẬN DẠNG**

| Index | Ký tự | Loại |
|-------|-------|------|
| 0-9 | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 | Chữ số |
| 10-35 | A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z | Chữ hoa |
| 36-46 | a, b, d, e, f, g, h, n, q, r, t | Chữ thường |
