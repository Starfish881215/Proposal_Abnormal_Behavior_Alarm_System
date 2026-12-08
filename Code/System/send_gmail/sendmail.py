import os
import oauth2client
import mysql.connector
from oauth2client import client
from oauth2client import tools
from oauth2client import file
from mysql.connector import Error

# Try to get the connection of DB.
try:
    # Get the connection of DB.
    connection = mysql.connector.connect(host='localhost',
                                         database='video',
                                         user='root',
                                         password='')
    # SQL
    sql_select_Query = "select * from logindata"
    cursor = connection.cursor()
    # Execute the SQL.
    cursor.execute(sql_select_Query)
    # get all records
    records = cursor.fetchall()
    
    # Find the rows of DB.
    print("\nPrinting each row")
    for row in records:
        print("Name = ", row[0], )
        print("Account = ", row[1])
        print("Password  = ", row[2])
        print("Phone  = ", row[3])
        print("Email  = ", row[4])
        print("Unit  = ", row[5])
        print("Lineid  = ", row[6], "\n")
        
# If the connectino failed.
except mysql.connector.Error as e:
    print("Error reading data from MySQL table", e)
finally:
    if connection.is_connected():
        connection.close()
        cursor.close()
        print("MySQL connection is closed")

# Try to get the args.
try:
    import argparse
    flags = argparse.ArgumentParser(parents=[tools.argparser]).parse_args()
except ImportError:
    flags = None

# Define the variables of Gmail API.
SCOPES = 'https://mail.google.com/'
CLIENT_SECRET_FILE = 'credentials.json'
APPLICATION_NAME = 'Gmail API Quickstart'

# Functino get credentail witch belong to Gmail API.
def get_credentials():
    """Gets valid user credentials from storage.

    If nothing has been stored, or if the stored credentials are invalid,
    the OAuth2 flow is completed to obtain the new credentials.

    Returns:
        Credentials, the obtained credential.
    """
    home_dir = os.path.expanduser('~')
    credential_dir = os.path.join(home_dir, '.credentials')
    if not os.path.exists(credential_dir):
        os.makedirs(credential_dir)
    credential_path = os.path.join(credential_dir,
                                   'gmail-quickstart.json')

    store = oauth2client.file.Storage(credential_path)
    credentials = store.get()
    if not credentials or credentials.invalid:
        flow = client.flow_from_clientsecrets(CLIENT_SECRET_FILE, SCOPES)
        flow.user_agent = APPLICATION_NAME
        if flags:
            credentials = tools.run_flow(flow, store, flags)
        else: # Needed only for compatability with Python 2.6
            credentials = tools.run(flow, store)
        print('Storing credentials to ' + credential_path)
    return credentials

import base64
from email.mime.text import MIMEText
from httplib2 import Http
from apiclient.discovery import build

credentials = get_credentials()
service = build('gmail', 'v1', http=credentials.authorize(Http()))

def SendMessage(service, user_id, message):
  """Send an email message.

  Args:
    service: Authorized Gmail API service instance.
    user_id: User's email address. The special value "me"
    can be used to indicate the authenticated user.
    message: Message to be sent.

  Returns:
    Sent Message.
  """
  try:
    message = (service.users().messages().send(userId=user_id, body=message)
               .execute())
    print('Message Id: %s' % message['id'])
    return message
  except Exception as error:
      print('An error occurred: %s' % error)


def CreateMessage(to, subject, message_text):
  """Create a message for an email.

  Args:
    sender: Email address of the sender.
    to: Email address of the receiver.
    subject: The subject of the email message.
    message_text: The text of the email message.

  Returns:
    An object containing a base64 encoded email object.
  """
  message = MIMEText(message_text)
  message['to'] = to
  # message['from'] = sender
  message['subject'] = subject
  raw_message = base64.urlsafe_b64encode(message.as_string().encode("utf-8"))
  return {'raw': raw_message.decode("utf-8")}

# Create the message.
testMessage = CreateMessage('GTopic2021Abnormal@gmail.com', 'subject','會員資料'+ "\n"+"Name = "+row[0]+ "\n"+
                            "Account = "+ row[1]+ "\n"+"Password = "+ row[2]+ "\n"+"Phone = "+ row[3]+ "\n"+"Email = "+row[4]
                           + "\n"+"Unit = "+ row[5] + "\n"+"Lineid = "+ row[6]+ "\n")

# Send the message to mail box.
testSend = SendMessage(service, 'me', testMessage)