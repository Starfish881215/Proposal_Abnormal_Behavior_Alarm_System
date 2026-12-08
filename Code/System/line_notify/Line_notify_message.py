# -*- coding: utf-8 -*-
"""
Created on Tue Aug 24 16:05:41 2021

@author: USER
"""
import requests
import argparse


#img = "S__54558723.jpg"

def lineNotifyMessage(token, msg): 
    # Define the variables.
    LINE_ACCESS_TOKEN = token
    url = "https://notify-api.line.me/api/notify"
    # Set the image.
    file = {'imageFile' : open(img,'rb')} if img else None
    # Set data.
    data = ({
            'message': msg
        })
    # Set the header of Line API.
    LINE_HEADERS = {"Authorization":"Bearer " + LINE_ACCESS_TOKEN}
    # Request to the host.
    session = requests.Session()
    # Send the message and image to line group.
    r = session.post(url, headers=LINE_HEADERS, files=file, data=data)
    return r.text
	
if __name__ == '__main__':
    # Set the args.
    parse = argparse.ArgumentParser()
    parse.add_argument("--token", type=str, default="YOUR_LINE_NOTIFY_TOKEN")
    parse.add_argument("--message", type=str, default="偵測到疑似異常現象正在發生!!!")
    parse.add_argument("--image", type=str, default=None)
    args = parse.parse_args()
    token = str(args.token)
    img = args.image
    message = str(args.message)
    # Main function.
    lineNotifyMessage(token, message)