# Imports
import time
import sys
import subprocess
import colors

# Define

def run(command):
    subprocess.run(command, shell=True, check=True)

# Commands

print(colors.GREEN + " Bin Hider - Made By KFour")
print(colors.GREEN + " Made To Make Moving Bins Easier!")
print(colors.GREEN + " Use A Ubuntu Server For This To Work!")

print(colors.GREEN + " Installing Nginx....")
run("apt install nginx -y")
run("systemctl enable nginx")
run("systemctl start nginx")
time.sleep(10)

print(colors.GREEN + " Getting Bins....")
run("wget http://YOURBINSERVERIP/ARCHNAME")
run("wget http://YOURBINSERVERIP/ARCHNAME")
run("wget http://YOURBINSERVERIP/ARCHNAME")
run("wget http://YOURBINSERVERIP/ARCHNAME")
run("wget http://YOURBINSERVERIP/ARCHNAME")
run("wget http://YOURBINSERVERIP/ARCHNAME")
run("wget http://YOURBINSERVERIP/ARCHNAME")
run("wget http://YOURBINSERVERIP/ARCHNAME")
run("wget http://YOURBINSERVERIP/ARCHNAME")
run("wget http://YOURBINSERVERIP/ARCHNAME")
time.sleep(10)

print(colors.GREEN + " Successfully Downloaded Bins!")
print(colors.GREEN + " Moving Bins To /var/www/html")
time.sleep(10)
run("sudo mv ARCHNAME /var/www/html")
time.sleep(10)
print(colors.GREEN + " Successfully Moved Bins To /var/www/html")
input(colors.GREEN + " Press Enter To Exit...")
exit()