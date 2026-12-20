'''text >>> voice
pyttsx3 install
'''


import pyttsx3

txt_s = pyttsx3.init()  # init is a class inisde package pyttsx3
text = input("enter the text:")
voices = txt_s.getProperty('voices')
txt_s.setProperty('voice',voices[1].id) # change voice from male to female
txt_s.setProperty('volume',1.0) # change to high volume
txt_s.setProperty('rate',120) # change the speed
txt_s.say(text) # say is the function inside init class
txt_s.runAndWait()
