#!/bin/bash

file=../../Desktop/IMG_1949.MOV

ffmpeg -i $file IMG_1949%05d.png
