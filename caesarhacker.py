print("Enter the encrypted Caesar cipher message to hack")
message = input('> ').upper()
SYMBOLS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

for key in range(len(SYMBOLS)):  # loops through each possible key
    translated = ''


    for symbol in message:
        if symbol in SYMBOLS:
            num = SYMBOLS.find(symbol)  # gets the number of the symbol
            num = num - key  # decrypt the number

            # handle wrap-around if num < 0
            if num < 0:
                num = num + len(SYMBOLS)

            translated = translated + SYMBOLS[num]

        else:
            # add symbol without decrypting
            translated = translated + symbol

    print('Key #{}: {}'.format(key, translated))
