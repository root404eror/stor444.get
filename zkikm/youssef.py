import requests
import socket
url = "https://www.whatsmydns.net/"
domian = 'www.whatsmydns.net'
ip = socket.gethostbyname(domian)
try:
    response= requests.get(url , timeout=5)
    if response.status_code== 200:
        print('true' ,url ,"yes")

except:
    print('no' , url , 'down' , response.status_code)
 



    








