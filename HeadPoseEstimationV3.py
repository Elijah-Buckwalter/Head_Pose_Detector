import cv2
import mediapipe as mp
import numpy as np
import time

mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(min_detection_confidence = 0.5, min_tracking_confidence= 0.5)

mp_drawing= mp.solutions.drawing_utils

drawing_spec = mp_drawing.DrawingSpec(thickness=1, circle_radius=1)

# Webcam
#is_webcam = True
#cap = cv2.VideoCapture(0)

# Video
is_webcam = False
cap = cv2.VideoCapture("videos/vid_1.mp4")

# Output video writer (initialized on first frame once dimensions are known)
output_path = "videos/demo_output.mp4"
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out_fps = cap.get(cv2.CAP_PROP_FPS)
if not out_fps or out_fps <= 0:
    out_fps = 20.0
out = None

State = []

while cap.isOpened():
    success, image = cap.read()
    if not success:
        break

    start = time.time()


    # Flip the image horizontally for a later selfie-view display
    # Also convert the color space from BGR to RGB
    image = cv2.cvtColor(cv2.flip(image, 1), cv2.COLOR_BGR2RGB)

    # To improve performance
    image.flags.writeable = False

    #Get the result
    results = face_mesh.process(image)

    # To improve performance
    image.flags.writeable = True

    # Convert the color space from RGB to BGR
    image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

    img_h, img_w, img_c = image.shape

    if out is None:
        out = cv2.VideoWriter(output_path, fourcc, out_fps, (img_w, img_h))

    face_3d = []
    face_2d = []

    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:
            for idx, lm in enumerate(face_landmarks.landmark):
                # ID values for Eyes, Ears, Nose, Ect.
                if idx == 33 or idx == 2663 or idx == 1 or idx == 61 or idx == 291 or idx == 199:
                    if idx == 1:
                        nose_2d = (lm.x * img_w, lm.y * img_h)
                        nose_3d = (lm.x * img_w, lm.y * img_h, lm.z * 3000)

                    x, y = int(lm.x * img_w), int(lm.y * img_h)

                    # Get the 2d Coordinates
                    face_2d.append([x,y])

                    # Get the 3D Coordinates
                    face_3d.append([x,y,lm.z])

            # Convert it to the NumPy array
            face_2d = np.array(face_2d, dtype= np.float64)

            # Convert it to the NumPy array
            face_3d = np.array(face_3d, dtype= np.float64)

            # The camera matrix
            focal_length = 1 * img_w

            cam_matrix = np.array([ [focal_length, 0, img_h / 2 ], 
                                    [0, focal_length, img_h / 2 ], 
                                    [0,0,1]])
                
            # The distortion parameters
            dist_matrix = np.zeros((4,1), dtype=np.float64)

            # Solve PnP
            success, rot_vec, trans_vec = cv2.solvePnP(face_3d, face_2d, cam_matrix, dist_matrix)

            # Get rotational matrix
            rmat, jac = cv2.Rodrigues(rot_vec)

            # Get angles
            angles, mtxR, mtxQ, Qx, Qy, Qz = cv2.RQDecomp3x3(rmat)

            # Get the y rotation degree
            x = angles[0] * 360
            y = angles[1] * 360
            z = angles[2] * 360

            # # See where the user's head is tilting when camrea is centered
            # if y < -10:
            #     text = "Looking Left"
            # elif y > 10:
            #     text = "Looking Right"
            # elif x < -10:
            #     text = "Looking Down"
            # elif x > 10:
            #     text = "Looking UP"
            # else:
            #     text = "Forward"

            # See where the user's head is tilting when camrea is to the right of the driver
            if -20 < y < -10:
                text = "Looking Forward"
            elif y > -10:
                text = "Looking Right"
            elif y < -20:
                text = "Looking Left"
            else:
                text = "Else"
            State.append(text)
            # print(State)
                
            # Display the nose Direction
            nose_3d_projection, jacobian = cv2.projectPoints(nose_3d, rot_vec, trans_vec, cam_matrix, dist_matrix)

            p1 = (int(nose_2d[0]), int(nose_2d[1]))
            p2 = (int(nose_2d[0] + y * 10) , int(nose_2d[1] - x * 10))

            cv2.line(image, p1, p2, (255, 0, 0), 3)

            #Add text on the image
            if is_webcam:
                cv2.putText(image, text, (20,50), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 2)
            cv2.putText(image, "x: " + str(np.round(x,2)), (500, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 225))
            cv2.putText(image, "x: " + str(np.round(x,2)), (500, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 225))
            cv2.putText(image, "x: " + str(np.round(x,2)), (500, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 225))
            print(len(State))
            if len(State) > 1000:
                check = True
                for i in State[len(State) - 1000: len(State)]:
                    x = State.index(i)
                    if not i == State[x + 1]:
                        check = False
                if check:
                    print("alert") #Sound effect from phone is to be put here

        end = time.time()
        totalTime = end - start
        if totalTime == 0:
            fps = 1/(totalTime+ 1)
        else:
            fps = 1/totalTime
        print("FPS: ", fps)

        
                
            

        cv2.putText(image, f'FPS: {int(fps)}', (20,450), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0,255,0), 2)

        mp_drawing.draw_landmarks(
            image = image,
            landmark_list = face_landmarks,
            connections = mp_face_mesh.FACEMESH_CONTOURS,
            landmark_drawing_spec = drawing_spec,
             connection_drawing_spec = drawing_spec)

    if out is not None:
        out.write(image)

    # Scale display image if larger than 1280x720 so it doesn't clip to a corner
    disp_w, disp_h = 1280, 720
    scale = min(disp_w / img_w, disp_h / img_h, 1.0)
    disp_image = cv2.resize(image, (int(img_w * scale), int(img_h * scale))) if scale < 1.0 else image

    cv2.imshow('Head Pose Estimation', disp_image)

    if cv2.waitKey(5) & 0xFF == 27:
        break

cap.release()
if out is not None:
    out.release()
cv2.destroyAllWindows()