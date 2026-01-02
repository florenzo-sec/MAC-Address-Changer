#!/usr/bin/python3
#THIS MACCHANGER ONLY WORKS FOR UNIX LIKE OPERATING SYSTEMS!


from subprocess import call #calling ifconfig
from os import getuid #checking current privileges
from optparse import OptionParser #getting command arguments


def get_arguments():
    
    parser = OptionParser()
    #interface and address args
    parser.add_option("-i", "--interface", dest="interface", help="Interface that will change it's MAC Address")
    parser.add_option("-m", "--mac", dest="mac", help="New MAC Address")

    (options,arguments) = parser.parse_args()

    #error handling
    if not options.interface:
        parser.error("Please specify an inteface, use --help for more info.")
    elif not options.mac:
        parser.error("Please specify a MAC Address, use --help for more info.")
    return options

def change_mac(interface,mac):
    print(f"[+] Changing {interface} MAC Address into {mac}")
    #turning interface off
    call(["ifconfig", interface , "down"])
    #changing mac
    call(["ifconfig" , interface , "hw", "ether", mac])
    #turning interface on
    call(["ifconfig", interface, "up"])

#privileges check, you can't change MAC address without being root(UID=0)
if getuid() != 0:
    
    print("You need root privileges to change your MAC Address, quitting...")
else:   
    options = get_arguments()
    change_mac(options.interface, options.mac)    



