import cv2
from ultralytics import YOLO

def main():
    # Load the YOLOv8 model
    # YOLOv8n is the nano model, which is fast and suitable for real-time processing
    model = YOLO("yolov8n.pt") 

    # Open the video capture
    # 0 is usually the default webcam. 
    # To use a video file instead, replace 0 with the path to your video file e.g., "video.mp4"
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open video source.")
        return

    print("Starting video stream. Press 'q' to quit.")

    while True:
        # Read a frame from the video capture
        success, frame = cap.read()

        if success:
            # Run YOLOv8 tracking on the frame, persisting tracks between frames
            # We use ByteTrack, which is an efficient and robust tracking algorithm
            results = model.track(frame, persist=True, tracker="bytetrack.yaml", verbose=False)

            # Visualize the results on the frame
            # The plot() function draws the bounding boxes, labels, and tracking IDs
            annotated_frame = results[0].plot()

            # Display the annotated frame
            cv2.imshow("Object Detection and Tracking", annotated_frame)

            # Break the loop if 'q' is pressed
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
        else:
            # Break the loop if the end of the video is reached or an error occurs
            print("Video stream ended or encountered an error.")
            break

    # Release the video capture object and close the display window
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
