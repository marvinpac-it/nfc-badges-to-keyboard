# read_moba_nfc.py

This Python script allows you to use an **NFC card reader (such as the ACR122U, or other PC/SC compliant readers)** to read NFC card UIDs on Windows, convert the UID into a decimal employee code (Mobatime System style), and automatically send that code to the active window as if it were typed on a keyboard (keyboard emulation).  
The main use case is for automatic logon, timesheet, or identification systems that expect keyboard input of badge numbers.

## Features

- Waits for a compatible NFC reader to be connected
- Waits for a card, reads its UID, and converts the first four bytes (little-endian) to a decimal code
- "Types" the code in the currently focused window, followed by a Tab
- Prints the card UID (hex and decimal) for debugging
- Handles card removals and repeated presentations robustly
- Exits gracefully on Ctrl+C

## Requirements

- **Windows PC**
- **NFC/Smartcard Reader** (e.g. ACR122U or equivalent) with driver installed
- **Python 3.8+**  
- **The following Python packages:**
  - `pyscard`
  - `pyautogui`

## Installation

1. **Install Python** (if not yet installed): [Download Python](https://www.python.org/downloads/)
2. **Install dependencies**:
    ```
    pip install -r requirements.txt
    ```
3. **(Windows only)**:  
   If you get errors related to missing DLLs, install the [Microsoft Visual C++ Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist?view=msvc-170).

## Usage

1. Connect your NFC reader device and ensure the drivers are installed.
2. Open a command prompt in the directory containing `read_moba_nfc.py`.
3. Run the script:
    ```
    python read_moba_nfc.py
    ```
4. The program will:
    - Wait for a compatible NFC reader (you can connect it even after starting the script)
    - Wait for an NFC card: when you present a card, it reads the UID, translates it, prints it, and "types" the code into the currently focused application as keyboard input (ending with `Tab`).

### Exiting

Press `Ctrl+C` in the console to quit gracefully.

---

## Creating a Standalone Windows Executable

To use the tool without Python installed, you can **convert it into a `.exe` file** using [PyInstaller](https://pyinstaller.org/):

1. **Install PyInstaller:**
    ```
    pip install pyinstaller
    ```

2. **Create the executable:**
    ```
    pyinstaller --onefile read_moba_nfc.py
    ```
    *This creates `read_moba_nfc.exe` inside the `dist` folder.*

    If you want the program to show a console window, use the command above.  
    If you want **no console window** (runs silently), add `--windowed`:
    ```
    pyinstaller --onefile --windowed read_moba_nfc.py
    ```

3. Launch the `.exe` from the `dist` folder.

**Note:** The `.exe` may be flagged by antivirus as suspicious due to its Python origin and keyboard emulation. This is a **false positive** for local use.

---

## Troubleshooting

- If you see `No smart card readers found. Please connect a reader...` — check USB connections and drivers.
- If nothing is typed into your target application, make sure its window has input focus when scanning a badge.
- For access denied or missing dependency errors, ensure dependencies are installed, and run as the correct user.
- For support of additional card types, or if your application expects different UID formats, modify the script accordingly.

---

## License

This project is licensed under the [MIT License](LICENSE).

---

## Credits

- Inspired by [pyscard](https://pyscard.sourceforge.io/) and [pyautogui](https://pyautogui.readthedocs.io/).
- NFC reader compatibility via PC/SC standard.

---

**For feature requests or custom format support, open an issue or contact the author.**
