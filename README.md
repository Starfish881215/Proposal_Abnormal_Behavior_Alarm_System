<div align="center">

<img src="Image/logo.gif" width="160" alt="logo">

# Abnormal Behavior Alarm System

This project moves beyond patrols and post-incident reviews by analyzing live video streams. It segments frames, recognizes people, detects anomalies, and sends alerts. The goal is to spot abnormal crowd behavior early, enabling timely action to prevent risks and improve public safety.

![Python](https://img.shields.io/badge/Python-3.7-3776AB?logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-YOLOv5%20%2B%20DeepSORT-EE4C2C?logo=pytorch&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-Keras-FF6F00?logo=tensorflow&logoColor=white)
![PHP](https://img.shields.io/badge/Web-PHP%20%2B%20MySQL-777BB4?logo=php&logoColor=white)

</div>

---

## Overview

Traditional surveillance relies on guards on patrol or on reviewing footage after something has already happened. This system analyzes live video streams directly: it splits the stream into frames, detects people and objects, and decides whether abnormal behavior such as a fight is taking place. When it finds one, it immediately alerts the responsible staff through LINE and email, and saves the clip so it can be searched and replayed later.

## Features

- **Multiple video sources**: webcam, YouTube Live streams, and local video files
- **Person and weapon detection with tracking**: YOLOv5 detects targets and DeepSORT keeps track of each person across frames
- **Abnormal behavior recognition**: a Keras video classification model detects violent behavior such as fighting
- **Real-time alerts**: LINE Notify messages with a snapshot, plus an email notification
- **Incident playback**: search saved clips by year, month, day, event type, location, and camera, then play them back
- **Member website**: system introduction, registration, and login pages

## Screenshots

| Website home page | Abnormal behavior detection |
|:---:|:---:|
| <img src="Image/網頁主畫面.png" width="420" alt="Website home page"> | <img src="Image/異常現象辨識功能頁面圖.png" width="420" alt="Detection screen"> |
| **LINE real-time alerts** | **Incident playback** |
| <img src="Image/即時通報功能頁面圖.png" width="300" alt="LINE alerts"> | <img src="Image/影片回放功能頁面圖.png" width="420" alt="Playback screen"> |

## System Architecture

The system has three main parts:

| Video stream processing | Abnormal behavior recognition (ML) | Real-time alert system |
|---|---|---|
| Video segmentation | Abnormal behavior model | Incident tracking data |
| Frame feature extraction | Abnormal object (weapon) model | Alert reminders |
| Object detection | Combined anomaly model | Alert notifications |
| Object tracking | | |

<details>
<summary><b>Architecture diagram</b></summary>
<br>
<div align="center"><img src="Image/功能架構圖.jpg" width="700" alt="Architecture diagram"></div>
</details>

<details>
<summary><b>System flow</b></summary>
<br>
<div align="center"><img src="Image/系統流程說明圖.png" width="520" alt="System flow"></div>
</details>

<details>
<summary><b>Detection and real-time video processing</b></summary>
<br>
<div align="center"><img src="Image/進行程序圖.png" width="520" alt="Processing flow"></div>
</details>

More UML diagrams (use case, sequence, activity, communication, component, and deployment diagrams) are in the [`Image/`](Image/) folder. The full system and user manuals are in [`Report/`](Report/).

## Project Structure

```
├── Code
│   ├── System
│   │   ├── track(human_and_weapon_detection)                # Person / weapon detection and tracking (YOLOv5 + DeepSORT)
│   │   ├── violence_detection(abnormal_behavior_detection)  # Violent behavior recognition (Keras)
│   │   ├── line_notify                                      # LINE Notify alerts
│   │   ├── send_gmail                                       # Email alerts via Gmail
│   │   └── get_video_pic                                    # Frame capture from video
│   └── Web
│       ├── HP                                               # Website (PHP / HTML / CSS / JS)
│       └── DB                                               # MySQL schema
├── Data                                                     # Database export
├── Image                                                    # Screenshots and UML diagrams
└── Report                                                   # System manual and user manual
```

## Before You Run It

**Model file**: the person-tracking model `crowdhuman_yolov5m.pt` (162 MB) exceeds GitHub's file size limit, so it is not included. Download it [here](https://drive.google.com/file/d/1gglIwqxaH2iTvy6lZlXuAcMpd_U0GCUb/view?usp=sharing) (from [Yolov5_DeepSort_Pytorch](https://github.com/mikel-brostrom/Yolov5_DeepSort_Pytorch)) and place it at:

```
Code/System/track(human_and_weapon_detection)/yolov5/crowdhuman_yolov5m.pt
```

**Credentials**: for security, the following are not included. Provide your own:

- `credentials.json` and `token.json` for `send_gmail/` and `Web/HP/`: create Gmail API credentials in the Google Cloud Console
- LINE Notify token: pass it with the `--token` argument, or replace `YOUR_LINE_NOTIFY_TOKEN` in `Line_notify_message.py`
- `video.sql` contains the table structure only; member data has been removed

## Acknowledgements

Person tracking is based on [mikel-brostrom/Yolov5_DeepSort_Pytorch](https://github.com/mikel-brostrom/Yolov5_DeepSort_Pytorch), which builds on [YOLOv5](https://github.com/ultralytics/yolov5) and [deep_sort_pytorch](https://github.com/ZQPei/deep_sort_pytorch).
