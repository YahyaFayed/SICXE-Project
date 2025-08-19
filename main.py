import math
# reading SICXE.txt
f = open("SICXE.txt", "r")
label = []
ins = []
ref = []
x = []
loc_ctr = []
obj_code = []

# dividing the lines into 3 lists: label, instruction and reference
for line in f:
    x = line.split()
    #print(x)
    if len(x) == 2:
        label.append('-----')
        ins.append(x[0])
        ref.append(x[1])
    elif len(x) == 3:
        label.append(x[0])
        ins.append(x[1])
        ref.append(x[2])
    elif len(x) == 1:
        label.append('-----')
        ins.append(x[0])
        ref.append('-----')

OPTAB = [["FIX", "1", "C4"],
         ["FLOAT", "1", "C0"],
         ["HIO", "1", "F4"],
         ["NORM", "1", "C8"],
         ["SIO", "1", "F0"],
         ["TIO", "1", "F8"],
         ["ADDR", "2", "90"],
         ["CLEAR", "2", "B4"],
         ["COMPR", "2", "A0"],
         ["DIVR", "2", "9C"],
         ["MULR", "2", "98"],
         ["RMO", "2", "AC"],
         ["SHIFTL", "2", "A4"],
         ["SHIFTR", "2", "A8"],
         ["SUBR", "2", "94"],
         ["SVC", "2", "B0"],
         ["TIXR", "2", "B8"],
         ["ADD", "3", "18"],
         ["ADDF", "3", "58"],
         ["AND", "3", "40"],
         ["COMP", "3", "28"],
         ["COMPF", "3", "88"],
         ["DIV", "3", "24"],
         ["DIVF", "3", "64"],
         ["J", "3", "3C"],
         ["JEQ", "3", "30"],
         ["JGT", "3", "34"],
         ["JLT", "3", "38"],
         ["JSUB", "3", "48"],
         ["LDA", "3", "00"],
         ["LDB", "3", "68"],
         ["LDCH", "3", "50"],
         ["LDF", "3", "70"],
         ["LDL", "3", "08"],
         ["LDS", "3", "6C"],
         ["LDT", "3", "74"],
         ["LDX", "3", "04"],
         ["LPS", "3", "D0"],
         ["MUL", "3", "20"],
         ["MULF", "3", "60"],
         ["OR", "3", "44"],
         ["RD", "3", "D8"],
         ["RSUB", "3", "4C"],
         ["SSK", "3", "EC"],
         ["STA", "3", "0C"],
         ["STB", "3", "78"],
         ["STCH", "3", "54"],
         ["STF", "3", "80"],
         ["STI", "3", "D4"],
         ["STL", "3", "14"],
         ["STS", "3", "7C"],
         ["STSW", "3", "E8"],
         ["STT", "3", "84"],
         ["STX", "3", "10"],
         ["SUB", "3", "1C"],
         ["SUBF", "3", "5C"],
         ["TD", "3", "E0"],
         ["TIX", "3", "2C"],
         ["WD", "3", "DC"]]

# opcode = OPTAB[0][2]
# print(opcode)
opRef = []
format = []
opcode = []
#formatOfProg = []
for i in range(0, len(OPTAB)):
    opRef.append(OPTAB[i][0])
    format.append(OPTAB[i][1])
    opcode.append(OPTAB[i][2])

def findFormat(ins, y):
    for i in range(0, len(OPTAB)):
        if('+' in ins[y]):
            return '4'
        elif(ins[y] == opRef[i]):
            break
    return format[i]

#Pass 1
# calculating the location counter
loc_ctr = []
loc_ctr.append(ref[0].upper().zfill(4))
loc_ctr.append(ref[0].upper().zfill(4))

for y in range(1, len(ins)-1):
    if (ins[y] == 'RESW'):
        #formatOfProg.append('-----')
        loc_ctr.append(hex( int(loc_ctr[y], 16) + int(ref[y])*3)[2:].upper() )

    elif(ins[y] == 'RESB'):
        #formatOfProg.append('-----')
        loc_ctr.append(hex( int(loc_ctr[y], 16) + int(ref[y]))[2:].upper())

    elif(ins[y] == 'BYTE'):
        #formatOfProg.append('-----')
        if('C' in ref[y]):
            loc_ctr.append(hex(int(loc_ctr[y], 16) + (len(ref[y])-3))[2:].upper())
        elif('X' in ref[y]):
            #q = round((len(ref[y])-3)/2)
            #print(int(loc_ctr[y],16)+q)
            loc_ctr.append(hex(int(loc_ctr[y], 16) + round((len(ref[y])-3)/2) )[2:].upper())
    elif(ins[y] == 'BASE'):
        baseRef = ref[y]
        loc_ctr.append(loc_ctr[y])
        #loc_ctr[y] = '----'

    else:
        formatNum = findFormat(ins, y)
        #formatOfProg.append(formatNum)
        if(formatNum == '1'):
            loc_ctr.append(hex(int(loc_ctr[y], 16) + 1)[2:].upper())
        elif(formatNum == '2'):
            loc_ctr.append(hex(int(loc_ctr[y], 16) + 2)[2:].upper())
        elif(formatNum == '3'):
            #if ('+' in ins[y]):
                #loc_ctr.append(hex(int(loc_ctr[y], 16) + 4)[2:].upper())
            #else:
                loc_ctr.append(hex(int(loc_ctr[y], 16) + 3)[2:].upper())
        elif(formatNum == '4'):
            loc_ctr.append(hex(int(loc_ctr[y], 16) + 4)[2:].upper())

        else:
            loc_ctr.append('-1')

print("Pass 1:")
for y in range(0, len(ins)):
    #print(loc_ctr[y],"\t" ,label[y],"\t", ins[y],"\t", ref[y])
    print(loc_ctr[y].zfill(4), "\t", label[y], "\t", ins[y], "\t", ref[y])

#Symbol Table
print("\n")
print("Symbol Table:")
for y in range(0, len(label)-1):
    if (label[y] != '-----'):
        if(label[y] == baseRef):
            base = loc_ctr[y].zfill(4)
            #print(base)
        print(label[y], "\t" ,loc_ctr[y].zfill(4))

#length of program
print("\n")
start = loc_ctr[0]
end = loc_ctr[len(loc_ctr)-1]
length = hex(int(end, 16) - int(start, 16))
print("Length of Program = " ,length[2:].upper())
print("------------------------------------------------------------------------------------------------------------------------------------------------------------------------------")
#-------------------------------------------------------------End of Pass 1------------------------------------------------------------------------------------------------

#Pass 2
#calculating object code
registers = [["A", "0"],
            ["X", "1"],
             ["L", "2"],
             ["B", "3"],
             ["S", "4"],
             ["T", "5"],
             ["F", "6"],
             ["PC", "8"],
             ["SW", "9"]]

reg = []
regNum = []

for i in range(0,len(registers)):
    reg.append(registers[i][0])
    regNum.append(registers[i][1])

def getRegisterNum(ref, i):
    if(',' in ref[i]):
        value1 = value2 = ''
        reg2 = ref[i][2:]
        reg1 = ref[i][:-2]
        for j in range(0,len(registers)):
            if(reg1 == reg[j]):
                value1 = regNum[j]
            elif(reg2 == reg[j]):
                value2 = regNum[j]
        return value1 + value2
    else:
        for j in range(0,len(registers)):
            if(ref[i] == reg[j]):
                return regNum[j] + '0'


def getOpcode(ins, i):
    d = ins[i]
    if ('+' in ins[i]):
        d = d[1:]
    for j in range(0,len(OPTAB)):
        if(d == opRef[j]):
            return opcode[j]

# def format3(ins, ref, a):
#     flag = '0'
#     part1 = bin(int(getOpcode(ins, a), 16))[2:].zfill(8)
#     e = '0'
#     x = '0'
#     if('#' in ref[a]):
#         n = '0'
#         i = '1'
#     if('@' in ref[a]):
#         n = '1'
#         i = '0'
#     if(',X' in ref[a]):
#         x = '1'
#         d = ref[a][:-2]
#     if('#' not in ref[a] and '@' not in ref[a]):
#         n = '1'
#         i = '1'
#     TA = ''
#     for z in range(1, len(ins)):
#         if('#' in ref[a]):
#             v = ref[a][1:]
#             if(v.isnumeric()):
#                 b = '0'
#                 p = '0'
#                 flag = '1'
#                 disp = hex(int(v))
#             elif(v == label[z]):
#                 TA = loc_ctr[z]
#         else:
#             if (ref[a] == label[z]):
#                 TA = loc_ctr[z]
#     if(flag == '0'):
#         disp = hex(int(TA,16) - int(loc_ctr[a+1],16)).zfill(3).upper()
#         if(int(disp,16) < 2048 and int(disp,16) > -2048):
#             b = '0'
#             p = '1'
#         else:
#         #return format4()
#             e = '1'
#             b = '1'
#             p = '0'
#     return hex(int((part1[:-2] + n + i + x + b + p + e), 2)) + disp

def convertTwosComplement(disp):
    abs_value = abs(int(disp, 16))
    binary_value = bin(abs_value)[2:].zfill(32)
    inverted_bits = ''.join('1' if bit == '0' else '0' for bit in binary_value)
    result_binary = bin(int(inverted_bits, 2) + 1)[2:]
    result_binary = result_binary.zfill(32)
    if disp.startswith('-'):
        result_binary = '1' + result_binary[1:]
    result_hex = hex(int(result_binary, 2))[2:]
    return result_hex.upper()


def calculateDisp(ins, ref, y):
    newRef = '-1'
    TA = ''
    if ('@' in ref[y] or '#' in ref[y]):
        newRef = ref[y][1:]
    if(',X' in ref[y]):
        newRef = ref[y][:-2]
    for a in range(1, len(ins)):
        if(newRef == '-1'):
            if(ref[y] == label[a]):
                TA = loc_ctr[a]
        else:
            if(newRef == label[a]):
                TA = loc_ctr[a]

    PC = loc_ctr[y+1]
    # if(ref[y] == 'CLOOP'):
    #     print(PC)
    if TA:
        disp = hex(int(TA,16) - int(PC,16)).upper()
        if disp.startswith('-'):
            disp = convertTwosComplement(disp)
        #if (ref[y] == 'CLOOP'):
            #print(disp)
            #print(int(TA,16), int(PC,16), int(TA,16) - int(PC,16))
        return disp
    else:
        return '0x0'

def baseRelative(ref,y, base):
    #print('IN base')
    newRef = '-1'
    TA = ''
    if ('@' in ref[y] or '#' in ref[y]):
        newRef = ref[y][1:]
    if (',X' in ref[y]):
        newRef = ref[y][:-2]
    for a in range(1, len(ins)):
        if (newRef == '-1'):
            if (ref[y] == label[a]):
                TA = loc_ctr[a]
        else:
            if (newRef == label[a]):
                TA = loc_ctr[a]
    if TA:
        dispBase = hex(int(TA, 16) - int(base,16))
        return dispBase
    else:
        return 'bbbb'

def calculateAddress(ref, y):
    address = ''
    for a in range(1, len(ins)):
        if (ref[y] == label[a]):
            address = loc_ctr[a].zfill(5)
    return address

def format3(ins, ref, y):
    part1 = bin(int(getOpcode(ins, y), 16))[2:].zfill(8)
    e = '0'
    b = '0'
    p = '1'
    x = '0'
    if(ref[y] == '-----'):
        n = '1'
        i = '1'
        p = '0'
        return hex(int((part1[:-2] + n + i + x + b + p + e), 2))[2:].upper().zfill(3) + '000'
    if('#' in ref[y]):
        i = '1'
        n = '0'
        if(ref[y][1:].isnumeric()):
            p = '0'
            disp = hex(int(ref[y][1:]))[2:].zfill(3).upper()
            return hex(int((part1[:-2] + n + i + x + b + p + e), 2))[2:].upper().zfill(3) + disp
        else:
            disp = calculateDisp(ins, ref, y)

    elif('@' in ref[y]):
        n = '1'
        i = '0'
        disp = calculateDisp(ins, ref, y)
    elif(',X' in ref[y]):
        x = '1'
        n = '1'
        i = '1'
        disp = calculateDisp(ins, ref, y)
    elif('#' not in ref[y] and '@' not in ref[y]):
        n = '1'
        i = '1'
        disp = calculateDisp(ins, ref, y)
    decimal_value = int(disp, 16)
    if decimal_value > 0x7FFFFFFF:
        decimal_value -= 0x100000000
        #print(decimal_value)
    if(decimal_value <= 2047 and decimal_value >= -2048):
        if(len(disp) == 8):
            return hex(int((part1[:-2] + n + i + x + b + p + e), 2))[2:].upper().zfill(3) + disp[5:].zfill(3)
        return hex(int((part1[:-2] + n + i + x + b + p + e), 2))[2:].upper().zfill(3) + disp[2:].zfill(3)
    elif(decimal_value > 2047 or decimal_value < -2048):
        #('IN')
        b = '1'
        p = '0'
        dispBase = baseRelative(ref,y,base)
        #print(dispBase)
        decimal_value = int(dispBase, 16)
        #print(decimal_value)
        if(decimal_value >= 0 and decimal_value <= 4095):
            return hex(int((part1[:-2] + n + i + x + b + p + e), 2))[2:].upper() + dispBase[2:].upper().zfill(3)
    else:
        e = '1'
        return hex(int((part1[:-2] + n + i + x + b + p + e), 2))[2:] + calculateAddress(ref, y)

        #base = calculateBase()
        #return hex(int((part1[:-2] + n + i + x + b + p + e), 2)) + base.zfill(5)


def format4(ins, ref, y):
    part1 = bin(int(getOpcode(ins, y), 16))[2:].zfill(8)
    e = '1'
    x = '0'
    b = '0'
    p = '0'
    if ('#' in ref[y]):
        i = '1'
        n = '0'
        if (ref[y][1:].isnumeric()):
            address = hex(int(ref[y][1:]))[2:].zfill(5).upper()
            return hex(int((part1[:-2] + n + i + x + b + p + e), 2))[2:].upper().zfill(3) + address
        else:
            for a in range(1, len(ins)):
                if (ref[y][1:] == label[a]):
                    address = loc_ctr[a].zfill(5)
            return hex(int((part1[:-2] + n + i + x + b + p + e), 2))[2:].upper().zfill(3) + address
    else:
        n = '1'
        i = '1'
        return hex(int((part1[:-2] + n + i + x + b + p + e), 2))[2:].upper().zfill(3) + calculateAddress(ref, y)


obj_code.append('------')
#print(formatOfProg)
#print(len(formatOfProg))
for i in range(1, len(ins)):
    if(ins[i] == 'RESW' or ins[i] == 'RESB' or ins[i] == 'BASE' or ins[i] == 'END'):
        obj_code.append('------')
    elif(ins[i] == 'BYTE'):
        if('C' in ref[i]):
            obj_code.append(hex(ord(ref[i][2])).upper()[2:] + hex(ord(ref[i][3])).upper()[2:] + hex(ord(ref[i][4])).upper()[2:])
        elif('X' in ref[i]):
            obj_code.append(ref[i][2:-1])

    elif(ins[i] == 'WORD'):
        obj_code.append(f'{(int(ref[i])):06X}')
    else:
        formatNum = findFormat(ins, i)
        if(formatNum == '1'):
            obj_code.append(getOpcode(ins, i))
        elif(formatNum == '2'):
            obj_code.append(getOpcode(ins, i) + getRegisterNum(ref,i))
        elif(formatNum == '3'):
            #obj_code.append('-----')
            #part1 = bin(int(getOpcode(ins, i),16))[2:].zfill(8)
            #print(getOpcode(ins, i))
            #obj_code.append(part1)
            obj_code.append(format3(ins, ref, i))
        elif(formatNum == '4'):
            obj_code.append(format4(ins, ref, i))
print("Pass 2:")
for y in range(0, len(ins)):
    #print(loc_ctr[y],"\t" ,label[y],"\t", ins[y],"\t", ref[y])
    print(loc_ctr[y].zfill(4), "\t", label[y], "\t", ins[y], "\t", ref[y], obj_code[y])




#     for j in range(0, len(OPTAB)):
#         if(ins[i] == opRef[j]):
#             obj_code.append(opcode[j])
#
# for i in range(1, len(ins)-1):
#     if (ins[i] == 'RESW' or ins[i] == 'RESB'):
#         obj_code.append('-----')
#     elif (',X' in ref[i]):
#         obj_code[i] += hex(int(loc_ctr[j], 16) + int('8000', 16))[2:]
#     elif (ins[i] == 'BYTE'):
#         obj_code.append(str(ord(ref[i][2])) + str(ord(ref[i][3])) + str(ord(ref[i][4])))
#     elif (ins[i] == 'WORD'):
#         obj_code.append(f'{(int(ref[i])):06X}')
#         # z = int(ref[i])
#         # B = f'{z:06X}'
#         # obj_code.append(B)
#
#     for j in range(1, len(ins)-1):
#         if(ref[i] == label[j]):
#             obj_code[i] += loc_ctr[j]
# obj_code.append('------')
# for y in range(0, len(ins)):
#     print(loc_ctr[y],"\t" ,label[y],"\t", ins[y],"\t", ref[y], "\t", obj_code[y], "\n")
#############################################################

# a = '64
# B = f'{a:06X}'
# print(B)

#Calculating the HTE record
#H record
print("H^", label[0], "^", f'{int(start, 16):06X}',"^",f'{int(length, 16):06X}')


#T record
object_codes = ""
startAddress = ref[0]
flag = 0
for y in range(1, len(obj_code)):
    # if (ins[y] == 'END'):
    #     flag = 1
    #     break
    if(ins[y] != 'RESW' and ins[y] != 'RESB' and ins[y] != 'END' and len(object_codes) <= 60 and len(object_codes)/2 != 29):
        if(obj_code[y] != '------'):
            object_codes+= obj_code[y]
            flag = 0
        endAddress = loc_ctr[y+1]
        #flag = 1
    #elif(ins[y] == 'RESW' or ins[y] == 'RESB'):
        #startAddress = loc_ctr[y+1]
        #print("New start address = ", startAddress)
    else:
        flag = 1
    lengthOfObjectCode = hex(int(endAddress, 16) - int(startAddress, 16))[2:]
    #print(lengthOfObjectCode)
    if(flag == 1 and lengthOfObjectCode != '0'):
        print("T^", startAddress.zfill(6).upper(), "^", lengthOfObjectCode.zfill(2).upper(), "^", object_codes)
        #print(endAddress, startAddress)
        object_codes = ""
        startAddress = endAddress
        #print(startAddress)
    elif(lengthOfObjectCode == '0' and ins[y+1] != 'RESW' and ins[y+1] != 'RESB'):
        startAddress = loc_ctr[y+1]

#M record
for y in range(1, len(ins)):
    if(ins[y].startswith('+') and not ref[y].startswith('#')):
        print("M^", hex(int(loc_ctr[y],16)+1)[2:].zfill(6),"^05", "+", label[0])


# length_obj_code = 0
# t_record = ""
# counter1 = 0  # counter to get the T record size
# temp1 = loc_ctr[0]  # start point
# position = 0
# counter2 = 0
# counter3 = 0
#
# # to get the first 10 instructions
# for counter1 in range(1, len(obj_code) - 1):
#     # checks if it's not RESW or RESB or BASE
#     if ins[counter1] not in ["RESW", "RESB", "BASE"]:
#         t_record += obj_code[counter1] + " "
#         counter2 = counter1
#         counter3 += 1  # counter that increments to count the elements
#
#     # stop before RESW or RESB and get the size
#     if counter3 == 10 or ins[counter1 + 1] in ["RESW", "RESB"]:
#         # it will reset the counter to begin the next T record
#         if ins[counter1] in ["RESW", "RESB", "WORD", "BASE"]:
#             counter3 = 0
#             continue
#
#         # length of this text record = "end" (counter2+1) - "start" current position
#         length_obj_code = int(loc_ctr[counter2 + 1], 16) - int(loc_ctr[position], 16)
#
#         length_of_prog = format(length_obj_code, 'x')
#         # if it's less than 2 bits then add "0"
#         if len(length_of_prog) < 2:
#             length_of_prog = "0" + length_of_prog
#
#         # print out T record
#         print(f"T^00{temp1}^{length_of_prog}^{t_record}")
#
#         # go to the next T record position
#         position = counter1 + 1
#         temp1 = loc_ctr[counter1 + 1]
#         t_record = ""
#         counter3 = 0
#
# # if the counter 3 is more than 1
# if counter3 > 1:
#     # length of this text record = "end" (counter2+1) - "start" current position
#     length_obj_code = int(loc_ctr[counter2 + 1], 16) - int(loc_ctr[position], 16)
#
#     length_of_prog = format(length_obj_code, 'x')
#     # if it's less than 2 bits then add "0"
#     if len(length_of_prog) < 2:
#         length_of_prog = "0" + length_of_prog
#
#     # print out T record
#     print(f"T^00{temp1}^{length_of_prog}^{t_record}")



# objectCodes = ""
# for i in range(1, len(obj_code)):
#     if(ins[i] == 'END'):
#         break
#     if ins[i] != "RESW" and ins[i] != "RESB" and ins[i] != "BASE" and len(objectCodes) < 60:
#         objectCodes += obj_code[i]
#
#         firstInstFormat = findFormat(ins, i)
#
#         if format == 4:
#             if len(objectCodes) == 8:
#                 startAddr = loc_ctr[i]
#         elif findFormat(ins, i) == '3':
#             if len(objectCodes) == 6:
#                 startAddr = loc_ctr[i]
#         elif findFormat(ins, i) == 2:
#             if len(objectCodes) == 4:
#                 startAddr = loc_ctr[i]
#
#         # if len(objectCodes) == 6:
#         #     startAddr = locationCtr[i]
#
#         endAddr = loc_ctr[i + 1]
#
#     if len(objectCodes) >= 60 or ins[i] == "RESW" or ins[i] == "RESB":
#
#         if objectCodes != "":
#
#             startAddrInt = int(startAddr, 16)
#             endAddrInt = int(endAddr, 16)
#             lenghOfTRecordInt = endAddrInt - startAddrInt
#             lenghOfTRecordHex = hex(lenghOfTRecordInt).upper()[2:]
#
#             if len(lenghOfTRecordHex) == 1:
#                 lenghOfTRecordHex = "0" + lenghOfTRecordHex
#
#                 # Printing T record
#             print("T " + startAddr.zfill(6) + " " + lenghOfTRecordHex + " " + objectCodes)
#
#         objectCodes = ""
#
# startAddrInt = int(startAddr, 16)
# endAddrInt = int(endAddr, 16)
# lenghOfTRecordInt = endAddrInt - startAddrInt
# lenghOfTRecordHex = hex(lenghOfTRecordInt).upper()[2:]
#
# if len(lenghOfTRecordHex) == 1:
#     lenghOfTRecordHex = "0" + lenghOfTRecordHex
#
#     # Printing T record
# print("T " + startAddr.zfill(6) + " " + lenghOfTRecordHex + " " + objectCodes)






#T record
# object_codes = ''
# for y in range(1, len(ins)):
#     while(ins[y] != 'RESW' or ins[y] != 'RESB' or len(object_codes) <= 60):
#         start
#         if(i)
#         object_codes += obj_code[y]




#T record
###COMMENT
# object_codes = []
# startOfObjectCode = loc_ctr[0]
# for i in range(1, len(ins)-1):
#     startOfObjectCode = loc_ctr[i];
#     if(ins[i] != 'RESW' and ins[i] != 'RESB' and i <=10):
#         object_codes[i] = object_codes[i] + obj_code[i]
#     else:
#         lengthOfObjectCode = hex(int(loc_ctr[i+1], 16) - int(startOfObjectCode, 16))
#         print(object_codes)
#         print(len(object_codes))
#         print("T^", f'{int(startOfObjectCode, 16):06X}', "^", f'{int(lengthOfObjectCode, 16):06X}', f'{int(start, 16):06X}', "^",object_codes)
################################################################


#E record
print("E^", ref[0].zfill(6))