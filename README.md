# HackIO24

This repository holds my component of my teams HackIO24 project. You can run the component by running the following commands.

```bash
conda create -n mp_legacy python=3.11 -y
conda activate mp_legacy
pip install mediapipe==0.10.21 opencv-python numpy
python HeadPoseEstimationV2.py   
```

You can change the visual source to a between video files and webcam by changing which line is commented out at the top of <HeadPoseEstimationV3.py> the video will be recorded and saved. 

An example of a saved video can be found here: <video controls src="videos/demo_output.mp4" title="Head_Pose_Stock_Video"></video>

1. designing an App

    1. primary function
      within that app the front facing camera tracks eye and head movement based on those paramaters we can conclude if that person is distracted or not distracted. If they are distracted send a message or alert (phone buzz or something similar).

    2. secondary function
      front facing camera constantly uses device speed and distance from the camera to detect if you are going to rear end someone and send an alert.

    3. Tri Function:
      Map, because we need to have an excuse for the user to use our app in the first place. Unless they have carplay.


2. Existing alternatives 
    1. All current alternatives only deal with digital distractions.


3. Things to add after the base project is finished
    1. weather app that telss you where to avoid due to bad weather
  

4. Work distribution
     Grapich Design + Backend Integration:
         Stevie
         Raghav
     Backend:
       Elijah
       Aaditya

5. TODO
       1. Dual Camera Integration in Flutter(Raghav)
       2. Front Facing Backend (selfie)(Eli)
       3. Back Facing Backend (Aditia)
       4. Google Maps Integration and Main App Design(Stevie)
       5. Full Integration (Stevie and Raghav)
   
