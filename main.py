import tkinter
import customtkinter
import pygame
import os 
from PIL import Image,ImageTk
from threading import *
import time
import math
customtkinter.set_appearance_mode("System")
customtkinter.set_default_color_theme("blue")

root = customtkinter.CTk()
root.title("Music Player")
root.geometry("500x500")
pygame.mixer.init()

listofSongs = ['C:\\Users\\asus\\OneDrive\\Desktop\\dsa\\music\\music\\0465. Spring - AShamaluevMusic.mp3','C:\\Users\\asus\\OneDrive\\Desktop\\dsa\\music\\music\\Swing-Machine-chosic.com_.mp3']
list_of_cover=['C:\\Users\\asus\\OneDrive\\Desktop\\dsa\\music\\img\\spring.jpg','C:\\Users\\asus\\OneDrive\\Desktop\\dsa\\music\\img\\Blues.jpg']

n=0
label1=None
def get_album_cover(song_name,n):
    global label1
    image1=Image.open(list_of_cover[n])
    image2=image1.resize((200,200))
    load=ImageTk.PhotoImage(image2)
    if label1 is None:
        label1 = tkinter.Label(root)
        label1.place(relx=0.5, rely=0.3,anchor=tkinter.CENTER)

    label1.configure(image=load)
    label1.image = load   # prevent garbage collection

    stripped_string=os.path.basename(song_name)

    song_name_label=tkinter.Label(root,text=stripped_string,background='black',foreground='white' )
    song_name_label.place(relx=0.5,rely=0.6,anchor=tkinter.CENTER)

def progress():
    a=pygame.mixer.Sound(f"{listofSongs[0]}")
    song_length=a.get_length() 
    while pygame.mixer.music.get_busy():
        current_time = pygame.mixer.music.get_pos() / 1000
        progressbar.set(current_time / song_length)
        time.sleep(0.5)



def Threading():
    t1 = Thread(target=progress)
    t1.start()




def play():
    Threading()
    global n
    current_song=n

    if n >= len(listofSongs):
        n = 0
    song_name=listofSongs[n]
    pygame.mixer.music.load(song_name)
    pygame.mixer.music.play(loops=0)   
    pygame.mixer.music.set_volume(0.5)

    get_album_cover(song_name,n)
  
    n=n+1

def skip_forward():
    play()

def skip_backward():
    global n
    n = (n - 2) % len(listofSongs)
    play()

def volume(value):
    pygame.mixer.music.set_volume(float(value))





playButton = customtkinter.CTkButton(root,text="Play",command=play)
playButton.place(relx=0.5,rely=0.7,anchor=tkinter.CENTER)

skip_f=customtkinter.CTkButton(root,text=">",command=skip_forward,width=2)
skip_f.place(relx=0.7,rely=0.7,anchor=tkinter.CENTER)

skip_b=customtkinter.CTkButton(root,text="<",command=skip_backward,width=2)
skip_b.place(relx=0.3,rely=0.7,anchor=tkinter.CENTER)



slider = customtkinter.CTkSlider(root,from_=0, to=1,command=volume)
slider.place(relx=0.5, rely=0.78, anchor=tkinter.CENTER)

progressbar = customtkinter.CTkProgressBar(root, progress_color='#42d1f5',border_width=.1,width=250)
progressbar.place(relx=0.5, rely=0.85, anchor=tkinter.CENTER)




root.mainloop()