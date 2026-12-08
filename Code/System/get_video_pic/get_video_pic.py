import cv2
import numpy as np
import argparse

def video_preview_img(path, column_count, output_height, output_path):
    
    # OpenCV open video.
    video = cv2.VideoCapture(path) 
    
    # If video is opened.
    if video.isOpened():
        
        # Set the variables of video frames, video hieght and width.
        total_frame = video.get(cv2.CAP_PROP_FRAME_COUNT) 
        video_width = video.get(cv2.CAP_PROP_FRAME_WIDTH)
        video_height = video.get(cv2.CAP_PROP_FRAME_HEIGHT) 
        
        # Set the variables of frame count and create a array of arithmetic sequence without head and tail.
        pics_count = column_count**2 
        pics = [] 
        pic_frames = np.linspace(0, total_frame, pics_count+2)[1:-1]
        
        # For loop to traverse.
        for pic_frame in pic_frames:
            # Set the frame size.
            video.set(cv2.CAP_PROP_POS_FRAMES, int(pic_frame))
            ret, frame = video.read() 
            # If the video still not end.
            if ret == True: 
                pics.append(frame)
    
    # If array pics not empty.
    if pics:
        arr = np.arange(0, (column_count ** 2)).reshape((column_count, column_count))
        img_combines = []
        for i in arr:
            # Find the frame in array
            img_list = pics[i[0]:i[-1]+1]
            # Combine the frames by hconcat
            h_img = cv2.hconcat(img_list)
            img_combines.append(h_img)
            
        # Combine the frames by vconcat
        result = cv2.vconcat(img_combines)
        # Reset the size of output image
        size = (int(output_height*video_width/video_height), output_height)
        result_resize = cv2.resize(
            result, size, interpolation=cv2.INTER_CUBIC
        ) 
        # Output the image.
        cv2.imwrite(output_path, result_resize)

if __name__ == '__main__':
    # Set args
    parse = argparse.ArgumentParser()
    parse.add_argument("--path", type=str)
    parse.add_argument("--output_path", type=str, help="Please input file path and file name.")
    args = parse.parse_args()
    path = args.path
    output_path = args.output_path
    
    # Call function
    video_preview_img(path, 1, 800, output_path)