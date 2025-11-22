# Instagram automation using python
from instabot import Bot
def automate_instagram(username, password):
    bot = Bot()
    bot.login(username=username, password=password)
    print("Logged in successfully!")
    return bot
if __name__ == "__main__":
    username = input("Enter your Instagram username: ")
    password = input("Enter your Instagram password: ")
    bot = automate_instagram(username, password)
    # Example: Upload a photo with a caption
    bot.upload_photo("path_to_your_photo.jpg", caption="Your caption here")
else:
    print("Please run this script directly to automate Instagram.")
    
