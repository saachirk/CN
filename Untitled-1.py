
def crc(data, gen):
    data = list(data)
    gen = list(gen)
    n = len(gen)

    for i in range(len(data) - n + 1):
        if data[i] == '1':
            for j in range(n):
                data[i + j] = (
                    '0' if data[i + j] == gen[j] else '1'
                )

    return ''.join(data[-(n - 1):])

data = input("Enter the data bits: ")
gen = input("Enter the generator bits: ")
appended_data = data + '0' * (len(gen) - 1)
remainder = crc(appended_data, gen)
transmitted_data = data + remainder

print("\nCRC Remainder:", remainder)
print("Transmitted Data:", transmitted_data)
received_data = input("\nEnter received data: ")
check = crc(received_data, gen)

if '1' not in check:
    print("No error detected!")
else:
    print("Error detected!")

    