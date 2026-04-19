import pyautogui
import time

points = {}  # 이름: 좌표 저장
names = [
    "tejo",
    "fade",
    "nyx",
    "harbor"
]

count = 0

while True:
    time.sleep(2)
    pos = pyautogui.position()

    key = names[count]
    points[key] = pos

    print(f"{key} = {pos}")

    count += 1
    if count == len(names):
        break

print("\n최종 저장된 좌표:")
print(points)
