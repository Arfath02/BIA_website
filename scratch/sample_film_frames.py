import cv2

cap = cv2.VideoCapture("static/assets/bia-brand-film.mp4")
total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
print(f"Frames: {total}, FPS: {cap.get(cv2.CAP_PROP_FPS)}, Size: {cap.get(3)}x{cap.get(4)}")

for idx, frac in enumerate([0.1, 0.35, 0.65, 0.9]):
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(total * frac))
    ok, frame = cap.read()
    if ok:
        out = f"scratch/film_sample_{idx}.jpg"
        cv2.imwrite(out, frame)
        print(f"Wrote {out}")
cap.release()
