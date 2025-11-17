# 🎯 Gesture Volume Control

Control your computer's volume using hand gestures! This project uses computer vision and hand tracking to provide a touchless volume control interface.

## ✨ Features

- 🖐️ **Hand Tracking**: Real-time hand detection using MediaPipe
- 🎚️ **Volume Control**: Control system volume by pinching thumb and index finger
- 📊 **Visual Feedback**: On-screen volume bar and percentage display
- ⚡ **Real-time Performance**: FPS counter for performance monitoring
- 🎨 **Clean UI**: Color-coded visual indicators

## 🛠️ Technologies Used

- **OpenCV**: Video capture and image processing
- **MediaPipe**: Hand tracking and landmark detection
- **pycaw**: Windows audio control
- **NumPy**: Numerical operations and interpolation

## 📋 Requirements

```bash
opencv-python
mediapipe
numpy
pycaw
comtypes
```

## 🚀 Installation

1. Clone the repository:
```bash
git clone https://github.com/SabryAlaa10/Gesture-Volume-Control.git
cd Gesture-Volume-Control
```

2. Install required packages:
```bash
pip install opencv-python mediapipe numpy pycaw comtypes
```

## 💻 Usage

Run the main script:
```bash
python "Gesture Volume Control.py"
```

### Controls:
- **Pinch**: Move thumb and index finger closer/apart to decrease/increase volume
- **Green Circle**: Appears when fingers are very close (minimum volume)
- **Q Key**: Exit the application

## 📁 Project Structure

```
Gesture-Volume-Control/
├── Gesture Volume Control.py    # Main application
├── HandTrackingModule.py         # Hand detection module
├── .gitignore                    # Git ignore file
└── README.md                     # This file
```

## 🎓 Key Concepts

This project demonstrates:
- Real-time video processing
- Hand landmark detection
- Distance calculation between points
- Range mapping (pixel distance → volume level)
- System integration (audio control)
- Performance optimization

## 📸 How It Works

1. **Capture Video**: Uses webcam for real-time video capture
2. **Detect Hands**: MediaPipe identifies hand landmarks
3. **Calculate Distance**: Measures distance between thumb and index finger
4. **Map to Volume**: Converts distance to volume level using interpolation
5. **Update System**: Sets Windows system volume
6. **Display Feedback**: Shows volume bar and percentage on screen

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements!

## 📝 License

This project is open source and available for educational purposes.

## 👨‍💻 Author

**Sabry Alaa**
- GitHub: [@SabryAlaa10](https://github.com/SabryAlaa10)

## 🙏 Acknowledgments

- MediaPipe for hand tracking
- OpenCV community
- pycaw library developers

---
⭐ Star this repo if you find it useful!
