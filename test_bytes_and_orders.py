data = [0x04, 0x1C, 0xA9, 0x22, 0xBF, 0x1E, 0x90]
print("UID bytes:", data)

for i in range(len(data) - 3):
    part = data[i:i+4]
    # Big endian
    num_be = (part[0]<<24) + (part[1]<<16) + (part[2]<<8) + part[3]
    # Little endian
    num_le = (part[3]<<24) + (part[2]<<16) + (part[1]<<8) + part[0]
    print(f'Bytes {i} to {i+3}: {part} | BE: {num_be} | LE: {num_le}')
