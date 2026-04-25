import cv2
import numpy as np

# Initialize webcam
cap = cv2.VideoCapture(0)

# Set resolution for better performance
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

# Track current filter
current_filter = 0
filters = ["Original", "Grayscale", "Blur", "Canny Edge", "Sepia", "HSV"]

def apply_filter(frame, filter_type):
    """Apply selected filter to the frame"""
    if filter_type == 0:  # Original
        return frame
    
    elif filter_type == 1:  # Grayscale
        return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    elif filter_type == 2:  # Blur
        return cv2.GaussianBlur(frame, (15, 15), 0)
    
    elif filter_type == 3:  # Canny Edge Detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 100, 200)
        return cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    
    elif filter_type == 4:  # Sepia
        sepia_filter = np.array([[0.272, 0.534, 0.131],
                                 [0.349, 0.686, 0.168],
                                 [0.393, 0.769, 0.189]])
        sepia = cv2.transform(frame, sepia_filter)
        sepia = np.clip(sepia, 0, 255).astype(np.uint8)
        return sepia
    
    elif filter_type == 5:  # HSV Color Space
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        return hsv
    
    return frame

print("===== IMAGE FILTERING APP =====")
print("Controls:")
print("  'n' - Next filter")
print("  'p' - Previous filter")
print("  'q' - Quit")
print("==============================")

while True:
    ret, frame = cap.read()
    
    if not ret:
        print("Error: Could not read frame")
        break
    
    # Apply the current filter
    filtered_frame = apply_filter(frame, current_filter)
    
    # Convert grayscale back to BGR for display (so all outputs are 3-channel)
    if len(filtered_frame.shape) == 2:
        filtered_frame = cv2.cvtColor(filtered_frame, cv2.COLOR_GRAY2BGR)
    
    # Add filter name on the frame
    cv2.putText(filtered_frame, filters[current_filter], (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    
    # Display the filtered frame
    cv2.imshow("Image Filtering App", filtered_frame)
    
    # Keyboard controls
    key = cv2.waitKey(1) & 0xFF
    
    if key == ord('q'):  # Quit
        print("Exiting...")
        break
    elif key == ord('n'):  # Next filter
        current_filter = (current_filter + 1) % len(filters)
        print(f"Filter: {filters[current_filter]}")
    elif key == ord('p'):  # Previous filter
        current_filter = (current_filter - 1) % len(filters)
        print(f"Filter: {filters[current_filter]}")

# Release resources
cap.release()
cv2.destroyAllWindows()
