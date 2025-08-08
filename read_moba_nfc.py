import time
from smartcard.System import readers
from smartcard.util import toHexString
from smartcard.Exceptions import NoCardException, CardConnectionException

def get_uid(data):
    """Convert first four bytes to little-endian int"""
    if len(data) >= 4:
        return data[0] + (data[1]<<8) + (data[2]<<16) + (data[3]<<24)
    else:
        return None

GET_UID = [0xFF, 0xCA, 0x00, 0x00, 0x00]

rlist = readers()
if len(rlist) == 0:
    print("No smart card readers found.")
    exit()

reader = rlist[0]
print(f"Using reader: {reader}")

while True:
    connection = reader.createConnection()
    try:
        connection.connect()
        data, sw1, sw2 = connection.transmit(GET_UID)
        if sw1 == 0x90 and sw2 == 0x00:
            print("Card detected!")
            print("Card UID (hex):", toHexString(data))
            card_id = get_uid(data)
            if card_id is not None:
                print("Card UID (LE first 4 bytes, decimal):", card_id)
            else:
                print("Card UID too short for conversion.")
        else:
            print("Failed to read UID. SW1={}, SW2={}".format(hex(sw1), hex(sw2)))
        # Wait for card removal
        while True:
            try:
                connection.transmit([0x00])  # send a dummy command
                time.sleep(0.2)
            except (NoCardException, CardConnectionException):
                print("Card removed. Waiting for next card...")
                break
    except NoCardException:
        time.sleep(0.2)  # No card, keep polling
