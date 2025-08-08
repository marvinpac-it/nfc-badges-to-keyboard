from smartcard.System import readers
from smartcard.util import toHexString

# Find PC/SC readers
rlist = readers()
if len(rlist) == 0:
    print("No smart card readers found.")
    exit()

reader = rlist[0]
print(f"Using reader: {reader}")

connection = reader.createConnection()
connection.connect()

print("Place a card on the reader...")

# APDU command to get the UID from ISO14443 cards (Mifare, etc.)
GET_UID = [0xFF, 0xCA, 0x00, 0x00, 0x00]

data, sw1, sw2 = connection.transmit(GET_UID)

if sw1 == 0x90 and sw2 == 0x00:
    print("Card UID:", toHexString(data))
else:
    print("Failed to read card UID. SW1 =", hex(sw1), "SW2 =", hex(sw2))
