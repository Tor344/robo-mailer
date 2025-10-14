import smtplib
import time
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

    def getSacrifice(self) -> list:
        mails = open(self.pathFileListMail, "r").read().splitlines()
        return mails


def sendMessageOneToMane():
    print("I need your account details which will pysh message", )
    login = input("Please enter your login: ")
    password = getpass("Please enter your password (special app password): ")
    pathFileListMail = input("Please enter your path file list with mail address: ") or 'list_mails.txt'
    message = input("Please enter your message: ")
    rodoMail = RoboMail(login,password,pathFileListMail, message)
    server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
    mails = rodoMail.getSacrifice()
    server.login(rodoMail.login, rodoMail.password)
    for mail in mails:
        server.sendmail(rodoMail.login, mail, rodoMail.message)
    server.quit()


def sendMessageManeToOne():
    print("sendMessageOneToMane")


def sendMessageManeToMane():
    print("sendMessageManeToMane")


def exit():
    print("Exiting...")
    return


MENU_OPTIONS = {
    "1": ("Spam with one account to mane accounts",sendMessageOneToMane),
    "2": ("Spam with multiple accounts to one account",sendMessageManeToOne),
    "3": ('Spam with multiple accounts to mane accounts', sendMessageManeToMane),
    "4": ('Exit', exit)
}


def printPanel():
    print("Welcome to the Robo Mail App")
    print("Select an option: ")
    for option in MENU_OPTIONS:
        print(f"{option}: {MENU_OPTIONS[option][0]}")


def chooseOption() :
    while True:
        choose = input(">> ").strip()
        if choose in MENU_OPTIONS:
            return choose
        print("Invalid option. Try again.")


def main():
    while True:
        printPanel()
        numberSelectedAction = chooseOption()
        action = MENU_OPTIONS[numberSelectedAction][1]
        action()
        time.sleep(10)
        import os
        os.system('cls' if os.name == 'nt' else 'clear')

if __name__ == "__main__":
    main()
