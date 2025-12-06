import cv2

# 開啟預設鏡頭（通常是 0）
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("無法開啟攝影機")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("無法取得畫面")
        break

    # 顯示畫面
    cv2.imshow("Camera", frame)

    # 按下 q 鍵退出
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# 釋放資源
cap.release()
cv2.destroyAllWindows()
