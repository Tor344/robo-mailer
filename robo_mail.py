import smtplib
from getpass import getpass

MESSAGE = """\
From: mymail@gmail.com
To: friend@gmail.com
Subject: Important!
Content-Type: text/plain; charset="UTF-8";

# {message}"""

class RoboMail:
    login = ""
    password = ""
    pathFileListMail = ""
    message = ""
    def __init__(self, login:str, password:str, pathFileListMail:str, message:str):
        self.login = login
        self.password = password
        self.pathFileListMail = pathFileListMail
        self.message = MESSAGE.format(message=message)

    def getMails(self) -> list:
        mails = open(self.pathFileListMail, "r").read().splitlines()
        return mails

    def sendMessage(self):
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        mails = self.getMails()
        server.login(self.login, self.password)
        for mail in mails:
            server.sendmail(self.login, mail, self.message)
        server.quit()



def main():
    print("Welcome to the Robo Mail App")
    print("I need your account details which will pysh message", )
    login = input("Please enter your login: ")
    password = getpass("Please enter your password (special app password): ")
    pathFileListMail = input("Please enter your path file list with mail address: ") or 'list_mails.txt'
    message = input("Please enter your message: ")
    rodoMail = RoboMail(login,password,pathFileListMail, message)
    rodoMail.sendMessage()


if __name__ == "__main__":
    main()

