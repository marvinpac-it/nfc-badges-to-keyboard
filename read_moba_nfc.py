import sys
import time
import pyautogui
from smartcard.System import readers
from smartcard.util import toHexString
from smartcard.Exceptions import NoCardException, CardConnectionException
from smartcard.pcsc.PCSCExceptions import EstablishContextException

def get_uid(data):
    if len(data) >= 4:
        return data[0] + (data[1]<<8) + (data[2]<<16) + (data[3]<<24)
    else:
        return None

GET_UID = [0xFF, 0xCA, 0x00, 0x00, 0x00]

def wait_for_reader():
    while True:
        try:
            rlist = readers()
            if len(rlist) == 0:
                print("No smart card readers found. Please connect a reader...", flush=True)
                time.sleep(5)
            else:
                return rlist[0]
        except (EstablishContextException):
            print("No smart card readers found. Please connect a reader...", flush=True)
            time.sleep(5)

def main():
    reader = wait_for_reader()
    print(f"Using reader: {reader}")

    while True:
        connection = reader.createConnection()
        try:
            connection.connect()
            try:
                data, sw1, sw2 = connection.transmit(GET_UID)
                if sw1 == 0x90 and sw2 == 0x00:
                    print("Card detected!")
                    print("Card UID (hex):", toHexString(data))
                    card_id = get_uid(data)
                    if card_id is not None:
                        print("Card UID (LE first 4 bytes, decimal):", card_id)
                        pyautogui.write(str(card_id))
                        pyautogui.press('tab')
                        print("(Sent via emulated keyboard)")
                    else:
                        print("Card UID too short for conversion.")
                    # Now wait for card removal as before
                    while True:
                        try:
                            connection.transmit([0x00])
                            time.sleep(0.2)
                        except (NoCardException, CardConnectionException):
                            print("Card removed. Waiting for next card...")
                            break
                elif sw1 == 0x63 and sw2 == 0x00:
                    # No card present or unable to read, silent wait and retry
                    time.sleep(0.5)
                else:
                    print(f"Failed to read UID. SW1={hex(sw1)}, SW2={hex(sw2)}")
                    time.sleep(0.5)
            except (NoCardException, CardConnectionException):
                time.sleep(0.5)  # Wait before retry on exception
        except (NoCardException, CardConnectionException):
            time.sleep(0.5)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExiting. Bye!")
        sys.exit(0)
