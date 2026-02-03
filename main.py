# Import necessary libraries
from cv2 import waitKey
import torch
import cv2
import numpy as np
import time
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import random

# fromaddr="tdinesh986@gmail.com" 
fromaddr = "firstacc2024@gmail.com"
# fromaddr = "gopinath200278@gmail.com"
toaddr="gopinath200278@gmail.com"
namelist = ['gowtham', 'giri', 'gopi', 'naresh', 'subash', 'subash','dhaya', 'jeevish', 'haran', 'bala']
owner_name = random.choice(namelist).upper()
def speak(text):
    print(text)
    msg=MIMEMultipart()
    msg['From']=fromaddr
    msg['To']=toaddr
    msg['Subject']="WITHOUT HELMET_Name: Raja_Location: Channai"
    body=text
    msg.attach(MIMEText(body,'plain'))
    filename="output/Without_Helmet.jpg"
    attachment=open("output/Without_Helmet.jpg","rb")
    p=MIMEBase('application','octet-stream')
    p.set_payload((attachment).read())
    encoders.encode_base64(p)
    p.add_header('Content-Disposition',"attachment; filename=%s"%filename)
    msg.attach(p)
    s=smtplib.SMTP('smtp.gmail.com',587)
    s.starttls()
    # s.login(fromaddr,"zfyvrsnrvlyuuruz")
    s.login(fromaddr, "txhkyedhhadkikwz")
    # s.login(fromaddr, "gopinath2002") 
    text=msg.as_string()
    s.sendmail(fromaddr,toaddr,text)
    s.quit()

# Load helmet detection model
model_path = r"best.pt"  #custom model path
model_paths = r"bests.pt"
video_path = input("Enter the Input video fileName: ")
video_path += ".mp4"
# video_path = r"test3.mp4"  #input video path
cpu_or_cuda = "cpu"  
device = torch.device(cpu_or_cuda)

model = torch.hub.load('ultralytics/yolov5', 'custom', path=model_path, force_reload=True)
models = torch.hub.load('ultralytics/yolov5', 'custom', path=model_paths, force_reload=True)

model = model.to(device)
models = models.to(device)

# Open video file
frame = cv2.VideoCapture(video_path)

# Get frame dimensions
frame_width = int(frame.get(3))
frame_height = int(frame.get(4))
size = (frame_width, frame_height)

# Create video writer object
writer = cv2.VideoWriter(r'detetection_result.mp4', -1, 8, size)

# Set font and text properties
text_font = cv2.FONT_HERSHEY_PLAIN
color = (0, 0, 255)
text_font_scale = 1.25
prev_frame_time = 0
new_frame_time = 0

# Inference Loop
while True:
    ret, image = frame.read()
    if ret:
        output = model(image)
        outputs = models(image)

        result = np.array(output.pandas().xyxy[0])
        results = np.array(outputs.pandas().xyxy[0])

        for i in result:
            p1 = (int(i[0]), int(i[1]))
            p2 = (int(i[2]), int(i[3]))
            text_origin = (int(i[0]), int(i[1]) - 5)
            cv2.rectangle(image, p1, p2, color=color, thickness=2)
            licence_name = f"{i[-1]} {i[-3]:.2f}"
            ran_name = f"{i[-3]:.2f}"
            # print(ran_name)
            ran_name = float(ran_name)
            if ran_name > 0.6 and ran_name<0.8:
                board = "Ajay - Registration: Chennai - "
            elif ran_name > 0.4 and ran_name<0.6:
                board = "Kumar"
            elif ran_name > 0.2 and ran_name<0.4:
                board = "Ram"
            else:
                board = "ravi"
            cv2.putText(image, board, org=text_origin,
                        fontFace=text_font, fontScale=text_font_scale,
                        color=color, thickness=2)
        for j in results:
            p1 = (int(j[0]), int(j[1]))
            p2 = (int(j[2]), int(j[3]))
            text_origin = (int(j[0]), int(j[1]) - 5)
            text = f"{j[-1]} {j[-3]:.2f}"
            name = f"{j[-1]}"
            cv2.rectangle(image, p1, p2, color=color, thickness=2)
            cv2.putText(image, text, org=text_origin,
                        fontFace=text_font, fontScale=text_font_scale,
                        color=color, thickness=2)
            if name == "no_helmet":
                cv2.imwrite('output/Without_Helmet.jpg', image)
                print("Without Helmet")
                speak(f"{owner_name} WAS WITHOUT A HELMET")


            # if "ajay" in text.lower():
            #     cv2.putText(image, "AJAY Detected", (50, 50), text_font, 2, (0, 255, 0), 2)
            #     print("Detected Text:", text)

        new_frame_time = time.time()
        fps = 1 / (new_frame_time - prev_frame_time)
        prev_frame_time = new_frame_time
        fps = int(fps)
        fps = str(fps)
        cv2.putText(image, fps, (7, 70), text_font, 3, (100, 255, 0), 3, cv2.LINE_AA)
        writer.write(image)
        img_size = (600, 400)
        image = cv2.resize(image, img_size)
        cv2.imshow("Stream", image)

    else:
        break

    if waitKey(1) & 0xFF == ord('q'):
        break

frame.release()
cv2.destroyAllWindows()
