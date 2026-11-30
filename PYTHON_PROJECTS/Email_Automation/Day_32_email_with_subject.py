'''
Now we will be using Python email package library to
add subject and to address in the mail...
# sending email including From,To mail with subject
'''
import smtplib
import email
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

#Give from address,to address,subject
From = "vinaysambana1@gmail.com"
To = "sambanasailaja@gmail.com"
Subject = "Python Full Stack with AI Classes"
msg = MIMEMultipart()
#print(msg)
msg['From'] = From
msg['To'] = To
msg['Subject'] = Subject
body = "Hope you guys are following Python Classes,make sure to practice well"
msg.attach(MIMEText(body))
#converting entire message to string format
text = msg.as_string()
#same as previous SMTP usage
server = smtplib.SMTP("smtp.gmail.com",587)
server.starttls()
server.login(From,"lcqt edia vsfo djbn")
server.sendmail(From,To,text)
print("Mail Sent")
server.quit()




























































