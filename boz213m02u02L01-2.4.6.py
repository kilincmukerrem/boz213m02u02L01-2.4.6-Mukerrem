digits = [ '1111110',   # 0
       '0110000',   # 1
       '1101101',   # 2
       '1111001',   # 3
       '0110011',   # 4
       '1011011',   # 5
       '1011111',   # 6
       '1110000',   # 7
       '1111111',   # 8
       '1111011',   # 9
       ]


def print_number(num):
    global digits
    digs = str(num)
    rows = [ '' for row in range(5) ]
    for d in digs:
        box = [ [' ',' ',' '] for row in range(5) ]
        ptrn = digits[ord(d) - ord('0')]
        if ptrn[0] == '1':
                box[0][0] = box[0][1] = box[0][2] = '#'
        if ptrn[1] == '1':
                box[0][2] = box[1][2] = box[2][2] = '#'
        if ptrn[2] == '1':
                box[2][2] = box[3][2] = box[4][2] = '#'
        if ptrn[3] == '1':
                box[4][0] = box[4][1] = box[4][2] = '#'
        if ptrn[4] == '1':
                box[2][0] = box[3][0] = box[4][0] = '#'
        if ptrn[5] == '1':
                box[0][0] = box[1][0] = box[2][0] = '#'
        if ptrn[6] == '1':
                box[2][0] = box[2][1] = box[2][2] = '#'
        for row in range(5):
            rows[row] += ''.join(box[row]) + ' '
    for row in rows:
        print(row)


print_number(int(input("Enter the number you wish to display: ")))
    
