#!/usr/bin/env python3
"""Analisis akurasi kreator v3: pose MediaPipe, jitter stabilisasi, safe-zone.
Lokal saja, tanpa pengenalan identitas. Output JSON angka."""
import json, os
import numpy as np
import cv2
import mediapipe as mp

OUT = os.path.expanduser("~/workspace/your_files/uji-editing-kreator")
WORK = os.path.join(OUT, "work")
FPS = 30.0
# kontak proksi frame-differencing putaran sebelumnya (frame @30fps)
PROXY = [106,141,168,225,252,300,336,428,471,552,576]
EVENTS = [(3.4,"kick"),(4.6,"punch"),(5.6,"kick"),(7.2,"punch"),(8.4,"scuffle"),
          (9.8,"punch"),(11.2,"punch"),(14.2,"punch"),(15.6,"kick"),(18.2,"fall"),(19.3,"scuffle")]
WRIST_ANKLE = [15,16,27,28]  # pergelangan tangan & kaki

def pose_track(path):
    # MediaPipe 0.10.21 solutions Pose (CPU). Versi 1.5.0 Tasks gagal di VM
    # ini: libEGL.so.1 tidak ada dan tidak bisa install tanpa sudo.
    pose = mp.solutions.pose.Pose(static_image_mode=False, model_complexity=1,
        min_detection_confidence=0.4, min_tracking_confidence=0.4)
    cap = cv2.VideoCapture(path)
    tracks, detected, total = [], 0, 0
    while True:
        ok, frame = cap.read()
        if not ok: break
        total += 1
        res = pose.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        poses = []
        if res.pose_landmarks:
            detected += 1
            p = res.pose_landmarks.landmark
            poses.append([(p[i].x, p[i].y, p[i].visibility) for i in WRIST_ANKLE])
        tracks.append(poses)
    cap.release(); pose.close()
    return tracks, detected, total

def joint_speed(tracks):
    """Kecepatan sendi maksimum antar-pose berurutan (matching nearest)."""
    speed = np.zeros(len(tracks))
    for i in range(1, len(tracks)):
        best = 0.0
        for cur in tracks[i]:
            for prev in tracks[i-1]:
                for j in range(4):
                    if cur[j][2] < 0.4 or prev[j][2] < 0.4: continue
                    d = np.hypot(cur[j][0]-prev[j][0], cur[j][1]-prev[j][1])
                    if d < 0.25:  # orang yang sama, bukan lompat antar-orang
                        best = max(best, d*FPS)
        speed[i] = best
    return speed

def jitter(path):
    cap = cv2.VideoCapture(path)
    prev, shifts = None, []
    win = cv2.createHanningWindow((320,180), cv2.CV_32F)
    while True:
        ok, frame = cap.read()
        if not ok: break
        g = cv2.resize(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), (320,180)).astype(np.float32)
        if prev is not None:
            (dx,dy), resp = cv2.phaseCorrelate(prev, g, win)
            if resp > 0.2 and abs(dx) < 40 and abs(dy) < 40:
                shifts.append((dx,dy))
        prev = g
    cap.release()
    s = np.array(shifts)
    jerk = np.diff(s, axis=0)
    return {"frames": len(s),
            "shift_std_px": [round(float(s[:,0].std()),3), round(float(s[:,1].std()),3)],
            "jerk_rms_px": round(float(np.sqrt((jerk**2).sum(axis=1).mean())),3),
            "jerk_p95_px": round(float(np.percentile(np.sqrt((jerk**2).sum(axis=1)),95)),3)}

def main():
    res = {}
    # --- Pose Warrior ---
    wsrc = os.path.expanduser("~/workspace/your_files/uji-sound-design/warrior-sesudah-sfxv2.mp4")
    tracks, det, total = pose_track(wsrc)
    speed = joint_speed(tracks)
    np.save(os.path.join(WORK,"warrior-joint-speed.npy"), speed)
    contacts = []
    for (t,kind), proxy in zip(EVENTS, PROXY):
        lo, hi = max(1,proxy-12), min(len(speed)-2, proxy+12)
        # kontak pose = frame kecepatan sendi mulai turun tajam setelah puncak ayunan
        seg = speed[lo:hi+1]
        peak = lo + int(np.argmax(seg))
        drop = peak
        for i in range(peak, min(hi, peak+8)):
            if speed[i+1] < 0.55*speed[peak]:
                drop = i+1; break
        contacts.append({"event":t,"kind":kind,"proxy_frame":proxy,
                         "pose_peak_frame":int(peak),"pose_contact_frame":int(drop),
                         "pose_contact_s":round(drop/FPS,3),
                         "delta_vs_proxy_ms":round((drop-proxy)/FPS*1000),
                         "peak_joint_speed":round(float(speed[peak]),3)})
    res["warrior_pose"] = {"frames":total,"pose_detected_frames":det,
        "detection_rate_pct":round(det/total*100,1),"contacts":contacts,
        "median_abs_delta_vs_proxy_ms":int(np.median([abs(c["delta_vs_proxy_ms"]) for c in contacts]))}
    # --- Pose Maftuh (safe zone vertikal) ---
    msrc = os.path.expanduser("~/workspace/your_files/uji-sound-design/maftuh-sesudah-sfxv2.mp4")
    mtracks, mdet, mtotal = pose_track(msrc)
    cx = [np.mean([j[0] for pose in fr for j in pose]) for fr in mtracks if fr]
    in_center = np.mean([(0.28 <= x <= 0.72) for x in cx])*100 if cx else 0
    res["maftuh_pose"] = {"frames":mtotal,"pose_detected_frames":mdet,
        "detection_rate_pct":round(mdet/mtotal*100,1),
        "subject_center_x_median":round(float(np.median(cx)),3) if cx else None,
        "frames_subject_in_vertical_center_pct":round(float(in_center),1)}
    # --- Jitter stabilisasi ---
    for name in ["warrior","maftuh"]:
        res[name+"_jitter_before"] = jitter(os.path.expanduser(
            f"~/workspace/your_files/uji-sound-design/{name}-sesudah-sfxv2.mp4"))
        res[name+"_jitter_after"] = jitter(os.path.join(WORK,f"{name}-stab.mp4"))
    with open(os.path.join(WORK,"analisis-kreator.json"),"w") as f:
        json.dump(res,f,indent=1)
    print(json.dumps(res,indent=1))

if __name__ == "__main__":
    main()
