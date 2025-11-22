# skype automate using python

from skpy import Skype
def automate_skype(username, password):
    skype = Skype(username, password)
    print("Logged in successfully!")
    return skype
if __name__ == "__main__":
    username = input("Enter your skype")
    password = input("enter your skype password: ")
    skype = automate_skype(username, password)
    # Example: Send a message to a contact
    contact = skype.contacts["contact_id"]  # Replace with actual contact ID
    skype.chat(contact).sendMsg("Hello from Skype automation!")
else:
    print("Please run this script directly to automate Skype.")





