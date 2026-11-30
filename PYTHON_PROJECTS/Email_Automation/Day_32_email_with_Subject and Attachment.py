'''
Now we will be using Python email package library to
add subject to address along with file attachment in the mail...
# sending email including From,To mail with subject and attachment file
'''
import smtplib
import email
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os

#Give from address,to address,subject and also google mail app pasword
From = "vinaysambana1@gmail.com"
To = "sambanasailaja@gmail.com"
Subject = "Email Automation using Python - Single User with Attachment"
app_password = "lcqt edia vsfo djbn"
body = "In This Project We Will Understand How Python is Useful in real world apps" 
msg = MIMEMultipart()
#print(msg)
msg['From'] = From
msg['To'] = To
msg['Subject'] = Subject
#now we need to attach a file
attach = "Day_32_email_with_subject.py"
msg.attach(MIMEText(body))
#now we need to get the file headers
part = MIMEBase('application','octet-stream')
#print(part)
part.set_payload(open(attach,'rb').read())
#once we set payload we need encode the data...
encoders.encode_base64(part)
part.add_header('Content-Disposition','attachment;filename="%s" '%(os.path.basename(attach)))
msg.attach(part)
#finally converting entire message to string format
text = msg.as_string(part)
#same as previous SMTP usage
server = smtplib.SMTP("smtp.gmail.com",587)
server.starttls()
server.login(From,app_password)
server.sendmail(From,To,text)
print("Mail Sent")
server.quit()

#Task : Bulk mails using Python ---> Use csv module to read mails from .csv
#file and send mails to multiple-users




























































