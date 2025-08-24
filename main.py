import cv2
import mediapipe as mp
import numpy as np

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles

# Initialize the hands detector with improved parameters
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,  # Detect up to 2 hands
    min_detection_confidence=0.7,  # Higher confidence threshold
    min_tracking_confidence=0.5
)

# To capture video from webcam
cap = cv2.VideoCapture(0)

# Set camera properties for better performance
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
cap.set(cv2.CAP_PROP_FPS, 30)

print("Hand Detection Started!")
print("Press 'ESC' to exit")

while True:
    # Read the frame
    success, img = cap.read()
    if not success:
        print("Failed to grab frame")
        break
    
    # Flip the image horizontally for a later selfie-view display
    img = cv2.flip(img, 1)
    
    # Convert BGR to RGB
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Process the image and detect hands
    results = hands.process(img_rgb)
    
    # Draw hand landmarks and bounding boxes
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # Draw the hand landmarks
            mp_drawing.draw_landmarks(
                img,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS,
                mp_drawing_styles.get_default_hand_landmarks_style(),
                mp_drawing_styles.get_default_hand_connections_style()
            )
            
            # Calculate bounding box
            h, w, c = img.shape
            x_coordinates = [landmark.x * w for landmark in hand_landmarks.landmark]
            y_coordinates = [landmark.y * h for landmark in hand_landmarks.landmark]
            
            x_min, x_max = int(min(x_coordinates)), int(max(x_coordinates))
            y_min, y_max = int(min(y_coordinates)), int(max(y_coordinates))
            
            # Add padding to bounding box
            padding = 20
            x_min = max(0, x_min - padding)
            y_min = max(0, y_min - padding)
            x_max = min(w, x_max + padding)
            y_max = min(h, y_max + padding)
            
            # Draw bounding box
            cv2.rectangle(img, (x_min, y_min), (x_max, y_max), (0, 255, 0), 2)
            
            # Add confidence text
            cv2.putText(img, "Hand Detected", (x_min, y_min - 10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    
    # Display hand count
    hand_count = len(results.multi_hand_landmarks) if results.multi_hand_landmarks else 0
    cv2.putText(img, f"Hands: {hand_count}", (10, 30), 
               cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    
    # Display the image
    cv2.imshow('Hand Detection', img)
    
    # Stop if escape key is pressed
    k = cv2.waitKey(30) & 0xff
    if k == 27:
        break

# Release resources
cap.release()
cv2.destroyAllWindows()
hands.close()