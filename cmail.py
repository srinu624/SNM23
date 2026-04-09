import smtplib 
from email.message import EmailMessage
def sendmail(to,subject,body):
    server=smtplib.SMTP_SSL('smtp.gmail.com',465)
    server.login('smajji162@gmail.com','jaif obsi vmxl yvgn')
    msg=EmailMessage()
    msg['FROM']='smajji1622gmail.com'
    msg['TO']=to                       #'jaganmohanmatsa@gmail.com'
    msg['SUBJECT']=subject                 #'Email automation using Flask'
    msg.set_content(body)
    server.send_message(msg)
    server.close()