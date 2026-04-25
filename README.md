# Real-Time Image Filters with OpenCV

This is a simple Python project that uses your webcam to apply different filters in real time. It's built using OpenCV and NumPy.

## Filters Included
The app has 6 different modes:
* Original (Normal view)
* Gray (Black and white)
* Blur (Gaussian blur)
* Edges (Canny edge detection)
* Sepia (Old photo look)
* HSV (Color space view)

## Setup
First, make sure you have Python installed. Then you can install the dependencies by running:

```bash
pip install opencv-python numpy
```

Or if you have a requirements file:

```bash
pip install -r requirements.txt
```

## Running the App
Just run the script from your terminal:

```bash
python image_filter.py
```

## Controls
Once the camera window is open, use these keys:
* **n** - Switch to the next filter
* **p** - Go back to the previous filter
* **q** - Close the application

## Notes
If your camera doesn't start, make sure no other apps (like Zoom or Teams) are using it. If you have an external webcam, you might need to change the camera index in the code from 0 to 1.
