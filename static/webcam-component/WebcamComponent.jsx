import { useState, useRef, useEffect } from "react";
import { Camera, X } from "lucide-react";

const WebcamComponent = ({ onCapture, onCancel }) => {
  const [stream, setStream] = useState(null);
  const [capturedImage, setCapturedImage] = useState(null);
  const videoRef = useRef(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    startCamera();
    return () => {
      if (stream) {
        stream.getTracks().forEach(track => track.stop());
      }
    };
  }, []);

  const startCamera = async () => {
    try {
      const mediaStream = await navigator.mediaDevices.getUserMedia({
        video: { facingMode: "environment" },
      });
      if (videoRef.current) {
        videoRef.current.srcObject = mediaStream;
        setStream(mediaStream);
      }
    } catch (err) {
      console.error("Camera error:", err);
      setError("Could not access camera. Please check permissions.");
    }
  };

  const capturePhoto = () => {
    if (videoRef.current) {
      const canvas = document.createElement("canvas");
      canvas.width = videoRef.current.videoWidth;
      canvas.height = videoRef.current.videoHeight;
      const ctx = canvas.getContext("2d");
      if (ctx) {
        ctx.drawImage(videoRef.current, 0, 0);
        const imageData = canvas.toDataURL("image/jpeg");
        setCapturedImage(imageData);
      }
    }
  };

  const retakePhoto = () => {
    setCapturedImage(null);
  };

  const confirmCapture = () => {
    if (capturedImage) {
      onCapture(capturedImage);
    }
  };

  if (error) {
    return (
      <div className="webcam-container">
        <div className="webcam-header">
          <h2>Camera Error</h2>
          <button className="webcam-close-btn" onClick={onCancel}>
            <X size={20} />
          </button>
        </div>
        <div className="webcam-error">
          <p>{error}</p>
          <button className="webcam-btn" onClick={startCamera}>
            Retry
          </button>
        </div>
      </div>
    );
  }

  if (capturedImage) {
    return (
      <div className="webcam-container">
        <div className="webcam-header">
          <h2>Confirm Image</h2>
          <button className="webcam-close-btn" onClick={onCancel}>
            <X size={20} />
          </button>
        </div>
        <div className="webcam-preview">
          <img src={capturedImage} alt="Captured" className="webcam-image" />
        </div>
        <div className="webcam-controls">
          <button className="webcam-btn webcam-btn-outline" onClick={retakePhoto}>
            Retake
          </button>
          <button className="webcam-btn" onClick={confirmCapture}>
            Use Image
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="webcam-container">
      <div className="webcam-header">
        <h2>Camera</h2>
        <button className="webcam-close-btn" onClick={onCancel}>
          <X size={20} />
        </button>
      </div>
      <div className="webcam-feed-container">
        <video
          ref={videoRef}
          autoPlay
          playsInline
          className="webcam-feed"
        />
      </div>
      <div className="webcam-controls">
        {!stream ? (
          <button className="webcam-btn" onClick={startCamera}>
            <Camera size={20} />
            Start Camera
          </button>
        ) : (
          <button className="webcam-btn" onClick={capturePhoto}>
            Capture Photo
          </button>
        )}
      </div>
    </div>
  );
};

export default WebcamComponent;