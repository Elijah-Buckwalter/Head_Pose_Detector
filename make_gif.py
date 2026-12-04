import cv2
from PIL import Image

cap = cv2.VideoCapture("videos/demo_output.mp4")
frames = []
target_w = 480
step = 2  # keep every 2nd frame to keep file size reasonable

idx = 0
while True:
    ok, frame = cap.read()
    if not ok:
        break
    if idx % step == 0:
        h = int(frame.shape[0] * (target_w / frame.shape[1]))
        resized = cv2.resize(frame, (target_w, h), interpolation=cv2.INTER_AREA)
        rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)
        frames.append(Image.fromarray(rgb))
    idx += 1

cap.release()

if frames:
    frames[0].save(
        "videos/demo_output.gif",
        save_all=True,
        append_images=frames[1:],
        duration=100,
        loop=0,
        optimize=True,
    )
    print(f"Saved {len(frames)} frames to videos/demo_output.gif")
else:
    print("No frames read from videos/demo_output.mp4")