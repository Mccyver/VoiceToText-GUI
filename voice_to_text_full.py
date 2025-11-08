import os
import threading
import customtkinter as ctk
from tkinter import filedialog, messagebox
from pydub import AudioSegment
import whisper
from time import sleep

# ตั้งค่าธีม GUI
ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")

# โหลดโมเดล Whisper
model = whisper.load_model("base")

# โปรแกรมหลัก
app = ctk.CTk()
app.title("🎧 Voice to Text Converter - Full Version")
app.geometry("650x500")

selected_files = []

# ฟังก์ชันเลือกหลายไฟล์
def select_files():
    global selected_files
    filetypes = [("Audio Files", "*.mp3 *.m4a *.wav *.flac")]
    selected_files = filedialog.askopenfilenames(title="เลือกไฟล์เสียง", filetypes=filetypes)
    if selected_files:
        files_box.delete("1.0", "end")
        for f in selected_files:
            files_box.insert("end", os.path.basename(f) + "\n")
        lbl_status.configure(text=f"เลือกแล้ว {len(selected_files)} ไฟล์")

# ฟังก์ชันแปลงเสียง
def convert_files():
    if not selected_files:
        messagebox.showwarning("ไม่มีไฟล์", "กรุณาเลือกไฟล์เสียงก่อนครับ!")
        return

    def process():
        progressbar.set(0)
        total = len(selected_files)

        for i, filepath in enumerate(selected_files, start=1):
            lbl_status.configure(text=f"🎙️ กำลังแปลง {os.path.basename(filepath)} ({i}/{total})...")
            app.update()

            try:
                # แปลงเป็น wav ชั่วคราว
                audio = AudioSegment.from_file(filepath)
                temp_path = "temp.wav"
                audio.export(temp_path, format="wav")

                # แปลงเสียงเป็นข้อความ
                result = model.transcribe(temp_path)
                text = result["text"]

                # บันทึกผลลัพธ์
                base_name = os.path.splitext(filepath)[0]
                save_path = f"{base_name}.txt"
                with open(save_path, "w", encoding="utf-8") as f:
                    f.write(text)

                if os.path.exists(temp_path):
                    os.remove(temp_path)

            except Exception as e:
                messagebox.showerror("เกิดข้อผิดพลาด", f"ไม่สามารถแปลงไฟล์ {os.path.basename(filepath)}\n{e}")

            progressbar.set(i / total)
            app.update()
            sleep(0.2)

        lbl_status.configure(text="✅ แปลงเสร็จทั้งหมดแล้ว!")
        messagebox.showinfo("เสร็จสิ้น", "บันทึกไฟล์ข้อความในโฟลเดอร์เดียวกับไฟล์เสียงแล้วครับ!")

    threading.Thread(target=process).start()

# ส่วน GUI
lbl_title = ctk.CTkLabel(app, text="🎙️ โปรแกรมแปลงเสียงเป็นข้อความ (Voice to Text)", font=("TH Sarabun New", 28))
lbl_title.pack(pady=20)

btn_select = ctk.CTkButton(app, text="📂 เลือกไฟล์เสียง", command=select_files, width=200, height=40)
btn_select.pack(pady=10)

files_box = ctk.CTkTextbox(app, width=500, height=180, font=("TH Sarabun New", 16))
files_box.pack(pady=10)

progressbar = ctk.CTkProgressBar(app, width=400)
progressbar.set(0)
progressbar.pack(pady=10)

btn_convert = ctk.CTkButton(app, text="▶️ เริ่มแปลงไฟล์ทั้งหมด", fg_color="green", height=40, command=convert_files)
btn_convert.pack(pady=10)

lbl_status = ctk.CTkLabel(app, text="ยังไม่ได้เลือกไฟล์", font=("TH Sarabun New", 16))
lbl_status.pack(pady=10)

app.mainloop()
