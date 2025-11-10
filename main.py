import sys

try:
    import requests
    from bs4 import BeautifulSoup
    from colorama import init
except:
    print('[!] installing libraries.')
    os.system('pip install -r requirements.txt')
    print('libraries were installed successfully.')
    sys.exit()

BLUE = '\033[34m'
GREEN = '\033[92m'
RED = '\033[31m'
YELLOW = "\033[33m"
LINK = "\033[94m"
RESET = "\033[0;0m"

init()

def banner():
    print(
RED+'''
          .AMMMMMMMMMMA.          
        .AV. :::.:.:.::MA.        
       A' :..        : .:`A       
      A'..              . `A.     
     A' :.    :::::::::  : :`A    
     M  .    :::.:.:.:::  . .M    
     M  :   ::.:.....::.:   .M    
     V : :.::.:........:.:  :V    
    A  A:    ..:...:...:.   A A   
   .V  MA:.....:M.::.::. .:AM.M   
  A'  .VMMMMMMMMM:.:AMMMMMMMV: A  
 :M .  .`VMMMMMMV.:A `VMMMMV .:M: 
  V.:.  ..`VMMMV.:AM..`VMV' .: V  
   V.  .:. .....:AMMA. . .:. .V   
    VMM...: ...:.MMMM.: .: MMV    
        `VM: . ..M.:M..:::M'      
          `M::. .:.... .::M       
           M:.  :. .... ..M       
           V:  M:. M. :M .V'''+GREEN+''' By BlackHacker'''+RED+'''
           `V.:M.. M. :M.V'''+LINK+''' https://github.com/Bl4ck-H4ck3r'''+RESET+
BLUE+'''

   ___   _   _     _  _          _                                
  / __| (_) | |_  | || |  _  _  | |__                             
 | (_ | | | |  _| | __ | | || | | '_ \                            
  \___| |_|  \__| |_||_|  \_,_| |_.__/                            
                 __         _   _                                 
  _  _   _ _    / _|  ___  | | | |  ___  __ __ __  ___   _ _   ___
 | || | | ' \  |  _| / _ \ | | | | / _ \ \ V  V / / -_) | '_| (_-<
  \_,_| |_||_| |_|   \___/ |_| |_| \___/  \_/\_/  \___| |_|   /__/
   __   _             _                                           
  / _| (_)  _ _    __| |  ___   _ _                               
 |  _| | | | ' \  / _` | / -_) | '_|                              
 |_|   |_| |_||_| \__,_| \___| |_|                                
                                                                  

 '''+RESET)
    global githube_username, pages                   
    try:
        githube_username = input(YELLOW + 'Username>>> ' + RESET)
        followers_count = int(input(YELLOW + 'Number of followers>>> ' + RESET))
        pages = (followers_count//50) + 1
    except:
        print(RED + 'invalide value' + RESET)
        sys.exit()

def find_followers(username):
    followers = list()
    for k in range(1, pages):
        r_followers = requests.get(f'https://github.com/{username}?page={str(k)}&tab=followers')
        s_followers = BeautifulSoup(r_followers.content, 'html.parser')
        f_followers = s_followers.find_all('span', attrs = {'class':'Link--secondary pl-1'})
        for f in f_followers:
            followers.append(f.text)
    return followers

def find_followings(username):
    followings = list()
    for k in range(1, pages):
        r_following = requests.get(f'https://github.com/{username}?page={str(k)}&tab=following')
        s_following = BeautifulSoup(r_following.content, 'html.parser')
        f_following = s_following.find_all('span', attrs = {'class':'Link--secondary pl-1'})
        for f in f_following:
            followings.append(f.text)
    return followings

def main():
    banner()
    followers = find_followers(githube_username)
    followings = find_followings(githube_username)
    print(BLUE + f'followers founded : {len(followers)}' + RESET)
    print(BLUE + f'followings founded : {len(followings)}' + RESET)
    print(50*'-')
    print(GREEN + '[!] does not follow you :' + RESET)
    for i in followings:
        if i not in followers:
            print(RED + i)
    print(RESET)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print()
        print(RED + f' [-] ^C received . shutting down server !' + RESET)
        sys.exit()