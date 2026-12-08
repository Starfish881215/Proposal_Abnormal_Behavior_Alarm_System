# -*- coding: utf-8 -*-

from __future__ import absolute_import
from __future__  import division
from __future__ import print_function
import tensorflow as tf
import numpy as np
from skimage.transform import resize
import cv2
import argparse
import os
from shutil import copyfile
import datetime
import time

# from tensorflow.python.client import device_lib
# print(device_lib.list_local_devices())


def mamon_videoFightModel2(weight, length):
    # Set the essentail model arguments.
    layers = tf.keras.layers
    models = tf.keras.models
    # losses = tf.keras.losses
    optimizers = tf.keras.optimizers
    # metrics = tf.keras.metrics
    # Number of classes (True or Fasle).
    num_classes = 2
    
    # Set the input frame size.
    input_shapes= (160, 160, 3)
    np.random.seed(1234)
    # Define the model.
    vgg19 = tf.keras.applications.vgg19.VGG19
    # Model VGG19 is use the imagenet wieght.
    base_model = vgg19(include_top=False, weights='imagenet', input_shape=input_shapes)
    # Freeze the layers except the last 4 layers
    #for layer in base_model.layers:
    #    layer.trainable = False
    
    # Create the model of VGG19 + LSTM.
    mm = models.Sequential()
    mm.add(base_model)
    mm.add(layers.Flatten())
    model = models.Sequential()

    model.add(layers.TimeDistributed(mm, input_shape=(length, 160, 160, 3)))
    model.add(layers.LSTM(30 , return_sequences= True))

    model.add(layers.TimeDistributed(layers.Dense(90)))
    model.add(layers.Dropout(0.1))

    model.add(layers.GlobalAveragePooling1D())

    model.add(layers.Dense(512, activation='relu'))
    model.add(layers.Dropout(0.3))

    model.add(layers.Dense(num_classes, activation="sigmoid"))

    adam = optimizers.Adam(lr=0.0005, beta_1=0.9, beta_2=0.999, epsilon=1e-08)
    model.load_weights(weight)
    # rms = optimizers.RMSprop()
    
    # Compile the model.
    model.compile(loss='binary_crossentropy', optimizer=adam, metrics=["accuracy"])

    return model

# @jit
def pred_fight(model,video):
    # Define the accuracy.
    acuracy = 0.9
    pred_test = model.predict(video)
    # If the model's return value is upper than accuracy, then return True, or return Flase.
    if pred_test[0][1] >= acuracy:
        return True, pred_test[0][1]
    else:
        return False, pred_test[0][0]


def violence_detection(file, length, save_path, cap, width, height):
    
    # Create the folder if it doesn't exsist.
    path = save_path + "/violence_detection/"
    folder = os.path.exists(path)
    if not folder:
        os.makedirs(path)
        
    # Set the array to contain the frames.
    Data_frames = np.zeros((length, 160, 160, 3), dtype=np.float)
    detected = False
    frame_count = 0
    
    # Start to dectect.
    while(cap.isOpened()):
        ret, frame = cap.read()
        # If the video still not end.
        if ret == True:
            # Resize the frmae.
            frame = cv2.resize(frame, (width, height), interpolation = cv2.INTER_AREA)
            frm = resize(frame, (160, 160, 3))
            # Expand the dimision.
            frm = np.expand_dims(frm,axis=0)
            # Described the frame with 0.0 - 1.0 range.
            if np.max(frm) > 1:
                frm = frm/255.0
            # Set the frame into array.
            # Data_frames[frame_count][:] = frm
            Data_frames[frame_count] = frm
            frame_count += 1
        else:
            # Define a array to contain frames.
            datav = np.zeros((1, length, 160, 160, 3), dtype=np.float)
            # datav[0][:][:] = Data_frames
            
            # Set the frames.
            datav[0] = Data_frames
            # To do detect.
            detected, percent = pred_fight(model22, datav)
            break
    
    cap.release()
    cv2.destroyAllWindows()
    
    # If detected the abnormal behavior.
    if detected:
        # Find the time that the abnormal behavior has been detected.
        now = datetime.datetime.now()
        yy = now.strftime("%Y")
        mm = now.strftime("%m")
        dd = now.strftime("%d")
        hh = now.strftime("%H")
        mn = now.strftime("%M")
        tt = yy+mm+dd+"_"+hh+mn
        # Copy the file to save path and rename the file name.
        copyfile(file, path + tt + "_abnormal_behavior.mp4")
        # Delete the origion file.
        os.remove(file)
        # Return
        return "True," + tt + "," + yy + "," + mm + "," + dd + "," + hh + "," + mn + ","
    else:
        # Return
        return "False,"

if __name__ == '__main__':
    # Set the args.
    parse = argparse.ArgumentParser()
    parse.add_argument("--video", type=str, default='fight.mp4', help="Path of the video for violence detection.")
    parse.add_argument("--save_path", type=str, default="C:/Users/User/Videos/", help="Video saved path.")
    args = parse.parse_args()
    file = args.video
    save_path = args.save_path
    
    # file = "C:/Users/User/Videos/violence_detection/20211103_0604_abnormal_behavior.mp4"
    # save_path = "C:/Users/User/Videos/"
    
    # Set the random seed number.
    np.random.seed(1234)
    
    # Open the video.
    cap = cv2.VideoCapture(file)
    # Find the video's length, width and height.
    length = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    width  = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    
    # Input the weight of model.
    model22 = mamon_videoFightModel2('mamonbest947oscombo.hdfs', length)
    # Make the predict function.
    model22._make_predict_function()
    
    # Output the boolean value and save video's time.
    print(violence_detection(file, length, save_path, cap, width, height))
    
    