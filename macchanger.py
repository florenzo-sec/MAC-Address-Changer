#!/usr/bin/python3
#THIS MACCHANGER ONLY WORKS FOR UNIX LIKE OPERATING SYSTEMS!

import re
from subprocess import check_output,call
from os import getuid #checking current privileges
from optparse import OptionParser #getting command arguments

mac_regex = r'([0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}'

#get CLI arguments using OptionParser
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
    if re.fullmatch(mac_regex,str(mac)): #check if new mac is valid using regex
        print(f"[+] Changing {interface} MAC Address into {mac}")
        #turning interface off
        call(["ifconfig", interface , "down"])
        #changing mac
        call(["ifconfig" , interface , "hw", "ether", mac])
        #turning interface on
        call(["ifconfig", interface, "up"])
    else:
        print("Invalid new MAC address.")

def get_current_mac(interface):

    result = check_output(["ifconfig", interface]) #ifconfig (not readable by regex re.search)
    mac_search_result = re.search(mac_regex, str(result)) #search for mac value using regex

    if mac_search_result:
        return mac_search_result.group(0) #return updated MAC Address
    else:
        return False


#privileges check, you can't change MAC address without being root(UID=0)
if getuid() != 0:   
    print("You need root privileges to change your MAC Address, quitting...")
else:   
    options = get_arguments()
    
    current_mac = get_current_mac(options.interface) if get_current_mac(options.interface) else False

    if current_mac:
        print(f"Current MAC: {current_mac}")

        change_mac(options.interface, options.mac)

        current_mac = get_current_mac(options.interface)
        if current_mac == options.mac:
            print("[+] MAC address has been succesfully changed.")
        else:
            print("[-] MAC address did not get changed.")
    else:
        print("Invalid interface.")