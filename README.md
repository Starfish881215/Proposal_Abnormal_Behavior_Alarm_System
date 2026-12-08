<div align="center">

<img src="Image/logo.gif" width="160" alt="logo">

# 異常現象智動辨識通報系統
### Proposal: Abnormal Behavior Alarm System

This project moves beyond patrols and post-incident reviews by analyzing live video streams. It segments frames, recognizes people, detects anomalies, and sends alerts. The goal is to spot abnormal crowd behavior early, enabling timely action to prevent risks and improve public safety.

![Python](https://img.shields.io/badge/Python-3.7-3776AB?logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-YOLOv5%20%2B%20DeepSORT-EE4C2C?logo=pytorch&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-Keras-FF6F00?logo=tensorflow&logoColor=white)
![PHP](https://img.shields.io/badge/Web-PHP%20%2B%20MySQL-777BB4?logo=php&logoColor=white)

</div>

---

## 專案簡介

傳統的監控多半仰賴人力巡邏或事後調閱影片。本系統直接分析即時影像串流，自動切割影格、辨識人物與物品、判斷是否有打架等異常行為，一旦偵測到就立即透過 LINE 與 Email 通報相關單位，並把異常片段存檔，方便事後查詢與回放。

## 功能特色

- **多種影像來源**：支援 Web CAM、YouTube Live 直播與本機影片
- **人物與武器偵測追蹤**：YOLOv5 偵測目標，DeepSORT 持續追蹤同一個人
- **異常行為辨識**：以 Keras 影片分類模型判斷是否發生打鬥等暴力行為
- **即時通報**：偵測到異常時推播 LINE Notify 訊息與截圖，並寄送 Email
- **影像紀錄回放**：依年份、月份、日期、事件種類、位置、攝影機查詢並播放異常片段
- **會員網站**：系統介紹、註冊與登入頁面

## 系統畫面

| 系統首頁 | 異常現象辨識 |
|:---:|:---:|
| <img src="Image/網頁主畫面.png" width="420"> | <img src="Image/異常現象辨識功能頁面圖.png" width="420"> |
| **LINE 即時通報** | **異常影像回放** |
| <img src="Image/即時通報功能頁面圖.png" width="300"> | <img src="Image/影片回放功能頁面圖.png" width="420"> |

## 系統架構

<div align="center">
<img src="Image/功能架構圖.jpg" width="700" alt="功能架構圖">
</div>

<details>
<summary><b>系統流程說明圖</b></summary>
<br>
<div align="center"><img src="Image/系統流程說明圖.png" width="520"></div>
</details>

<details>
<summary><b>辨識與即時視訊處理程序圖</b></summary>
<br>
<div align="center"><img src="Image/進行程序圖.png" width="520"></div>
</details>

更多 UML 圖（使用案例圖、循序圖、活動圖、通訊圖、元件圖、部署圖）都在 [`Image/`](Image/) 資料夾，完整說明見 [`Report/`](Report/) 中的《系統手冊》與《使用手冊》。

## 專案結構

```
├── Code
│   ├── System
│   │   ├── track(human_and_weapon_detection)        # YOLOv5 + DeepSORT 人物／武器偵測追蹤
│   │   ├── violence_detection(abnormal_behavior_detection)  # 暴力行為辨識（Keras）
│   │   ├── line_notify                              # LINE Notify 推播
│   │   ├── send_gmail                               # Gmail 寄信通報
│   │   └── get_video_pic                            # 擷取影片畫面
│   └── Web
│       ├── HP                                       # 系統網站（PHP / HTML / CSS / JS）
│       └── DB                                       # MySQL 資料表結構
├── Data                                             # 資料庫匯出檔
├── Image                                            # 系統截圖與 UML 圖
└── Report                                           # 系統手冊、使用手冊
```

## 使用前須知

**模型檔**：人物追蹤用的 `crowdhuman_yolov5m.pt`（162MB）超過 GitHub 單檔上限，沒有放在 repo 裡。請從 [這裡下載](https://drive.google.com/file/d/1gglIwqxaH2iTvy6lZlXuAcMpd_U0GCUb/view?usp=sharing)（來源：[Yolov5_DeepSort_Pytorch](https://github.com/mikel-brostrom/Yolov5_DeepSort_Pytorch)），放到：

```
Code/System/track(human_and_weapon_detection)/yolov5/crowdhuman_yolov5m.pt
```

**金鑰與帳號**：為了安全，以下內容沒有上傳，使用前請自行準備：

- `send_gmail/`、`Web/HP/` 的 `credentials.json` 和 `token.json`：到 Google Cloud Console 建立 Gmail API 憑證
- LINE Notify token：執行時用 `--token` 參數帶入，或改掉 `Line_notify_message.py` 裡的 `YOUR_LINE_NOTIFY_TOKEN`
- `video.sql` 只保留資料表結構，會員資料已移除

## 致謝

人物追蹤部分以 [mikel-brostrom/Yolov5_DeepSort_Pytorch](https://github.com/mikel-brostrom/Yolov5_DeepSort_Pytorch) 為基礎（包含 [YOLOv5](https://github.com/ultralytics/yolov5) 與 [deep_sort_pytorch](https://github.com/ZQPei/deep_sort_pytorch)）。
