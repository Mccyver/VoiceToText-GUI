@echo off
title สร้างโปรแกรม VoiceToText GUI
echo ==============================
echo  ติดตั้งโมดูลที่จำเป็น...
echo ==============================
pip install -r requirements.txt
echo ==============================
echo  สร้างไฟล์ .EXE ...
echo ==============================
pip install pyinstaller
pyinstaller --noconfirm --onefile --windowed --icon=mic.ico voice_to_text_full.py
echo ==============================
echo  เสร็จสิ้น! 
echo  ไฟล์อยู่ในโฟลเดอร์ "dist"
echo ==============================
pause
