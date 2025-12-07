import { useRef, useState, useEffect } from 'react';
import axios from 'axios';
import './App.css';

const API_URL = 'http://localhost:8000';

function App() {
  const canvasRef = useRef(null);
  const [isDrawing, setIsDrawing] = useState(false);
  const [prediction, setPrediction] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    const ctx = canvas.getContext('2d');
    ctx.fillStyle = 'white';
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.strokeStyle = 'black';
    ctx.lineWidth = 15;
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';
  }, []);

  const getCoordinates = (e) => {
    const canvas = canvasRef.current;
    const rect = canvas.getBoundingClientRect();
    if (e.touches) {
      return {
        x: e.touches[0].clientX - rect.left,
        y: e.touches[0].clientY - rect.top
      };
    }
    return {
      x: e.clientX - rect.left,
      y: e.clientY - rect.top
    };
  };

  const startDrawing = (e) => {
    e.preventDefault();
    const canvas = canvasRef.current;
    const ctx = canvas.getContext('2d');
    const coords = getCoordinates(e);
    ctx.beginPath();
    ctx.moveTo(coords.x, coords.y);
    setIsDrawing(true);
  };

  const draw = (e) => {
    if (!isDrawing) return;
    e.preventDefault();
    const canvas = canvasRef.current;
    const ctx = canvas.getContext('2d');
    const coords = getCoordinates(e);
    ctx.lineTo(coords.x, coords.y);
    ctx.stroke();
  };

  const stopDrawing = () => {
    setIsDrawing(false);
  };

  const clearCanvas = () => {
    const canvas = canvasRef.current;
    const ctx = canvas.getContext('2d');
    ctx.fillStyle = 'white';
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    setPrediction(null);
    setError(null);
  };

  const predictDigit = async () => {
    setIsLoading(true);
    setError(null);
    try {
      const canvas = canvasRef.current;
      const imageData = canvas.toDataURL('image/png');
      const response = await axios.post(API_URL + '/predict/base64', {
        image: imageData
      });
      setPrediction(response.data);
    } catch (err) {
      console.error('Loi khi goi API:', err);
      setError(
        err.response?.data?.detail ||
        'Không thể kết nối đến server. Vui lòng đảm bảo API đang chạy.'
      );
    } finally {
      setIsLoading(false);
    }
  };

  const renderProbabilities = () => {
    if (!prediction || !prediction.all_probabilities) return null;

    const entries = Object.entries(prediction.all_probabilities);
    entries.sort((a, b) => b[1] - a[1]);

    // Chi hien thi top 10
    const topEntries = entries.slice(0, 10);

    return topEntries.map((entry) => {
      const digit = entry[0];
      const prob = entry[1];
      const isActive = digit === prediction.predicted_label;

      return (
        <div key={digit} className={'prob-item' + (isActive ? ' active' : '')}>
          <span className="prob-digit">{digit}</span>
          <div className="prob-bar-container">
            <div className="prob-bar" style={{ width: prob + '%' }} />
          </div>
          <span className="prob-value">{prob.toFixed(1)}%</span>
        </div>
      );
    });
  };

  return (
    <div className="app">
      <header className="header">
        <h1>Nhận Dạng Chữ Viết Tay</h1>
        <p className="subtitle">Sử dụng CNN và EMNIST Dataset - 47 ký tự</p>
      </header>

      <main className="main-content">
        <div className="canvas-section">
          <h2>Viết ký tự vào ô bên dưới</h2>
          <div className="canvas-container">
            <canvas
              ref={canvasRef}
              width={280}
              height={280}
              className="drawing-canvas"
              onMouseDown={startDrawing}
              onMouseMove={draw}
              onMouseUp={stopDrawing}
              onMouseLeave={stopDrawing}
              onTouchStart={startDrawing}
              onTouchMove={draw}
              onTouchEnd={stopDrawing}
            />
          </div>

          <div className="button-group">
            <button onClick={clearCanvas} className="btn btn-secondary">
              Xóa
            </button>
            <button
              onClick={predictDigit}
              className="btn btn-primary"
              disabled={isLoading}
            >
              {isLoading ? 'Đang xử lý...' : 'Nhận Dạng'}
            </button>
          </div>
        </div>

        <div className="result-section">
          <h2>Kết Quả Nhận Dạng</h2>

          {error && <div className="error-message">{error}</div>}

          {prediction && !error && (
            <div className="prediction-result">
              <div className="predicted-digit">{prediction.predicted_label}</div>

              <div className="confidence-section">
                <p className="confidence-label">
                  Độ tin cậy: {prediction.confidence_score.toFixed(1)}%
                </p>
                <div className="progress-bar-container">
                  <div
                    className="progress-bar"
                    style={{ width: prediction.confidence_score + '%' }}
                  />
                </div>
              </div>

              <div className="probabilities-section">
                <h3>Xác suất các ký tự (Top 10):</h3>
                <div className="probabilities-grid">
                  {renderProbabilities()}
                </div>
              </div>
            </div>
          )}

          {!prediction && !error && (
            <div className="placeholder">
              <p>Viết một ký tự (0-9, A-Z, a-z) và nhấn "Nhận Dạng" để xem kết quả</p>
            </div>
          )}
        </div>
      </main>

      <footer className="footer">
        <p>Đồ Án Tốt Nghiệp - Nhận Dạng Chữ Viết Tay</p>
        <p className="tech-stack">React + FastAPI + TensorFlow/Keras + CNN</p>
      </footer>
    </div>
  );
}

export default App;
