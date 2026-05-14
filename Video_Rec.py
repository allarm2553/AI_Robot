import cv2
import os
import time

# --- ตั้งค่าเบื้องต้น ---
output_dir = 'dataset_videos'
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# เชื่อมต่อกล้อง
cap = cv2.VideoCapture(0)

# ดึงขนาดภาพจากกล้อง
frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = 20.0
fourcc = cv2.VideoWriter_fourcc(*'mp4v')

# ตัวแปรควบคุมการบันทึก
is_recording = False
out = None
video_counter = len([f for f in os.listdir(output_dir) if f.endswith('.mp4')])

print(f"ระบบพร้อมใช้งาน!")
print("กด 's' เพื่อ เริ่ม/หยุด บันทึกวิดีโอ")
print("กด 'q' เพื่อ ออกจากโปรแกรม")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    display_frame = frame.copy()

    # --- ส่วนตรรกะการบันทึก ---
    if is_recording and out is not None:
        out.write(frame)
        # แสดงจุดสีแดงแจ้งเตือนว่ากำลังอัด
        cv2.circle(display_frame, (30, 30), 10, (0, 0, 255), -1)
        cv2.putText(display_frame, "RECORDING", (50, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

    cv2.imshow("Video Recorder", display_frame)
    key = cv2.waitKey(1) & 0xFF

    # กด 'q' เพื่อออก
    if key == ord('q'):
        break

    # กด 's' เพื่อ เริ่ม/หยุด บันทึก
    elif key == ord('s'):
        if not is_recording:
            # เริ่มบันทึก: สร้างไฟล์ใหม่
            video_name = os.path.join(output_dir, f'video_{video_counter:04d}.mp4')
            out = cv2.VideoWriter(video_name, fourcc, fps, (frame_width, frame_height))
            is_recording = True
            print(f"กำลังบันทึก -> {video_name}")
        else:
            # หยุดบันทึก: ปิดไฟล์
            is_recording = False
            if out is not None:
                out.release()
                out = None
            print(f"หยุดบันทึกและเซฟไฟล์เรียบร้อย (ลำดับที่: {video_counter})")
            video_counter += 1

# เคลียร์ทรัพยากร
cap.release()
if out is not None:
    out.release()
cv2.destroyAllWindows()