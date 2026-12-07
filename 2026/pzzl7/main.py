from collections import defaultdict


def check_locked_substr(brcd, sbstr):
    chck_str = ""
    for _ in range(int(len(brcd)/len(sbstr))+1):
        chck_str += sbstr

    for i in range(len(brcd)):
        if brcd[i] != chck_str[i] and brcd[i] != '?':
            return False

    return True


def do_minlen(barcode):
    # I feel there is some opportunity for dp here... maybe not?
    for instr_len in range(1,len(barcode)+1):
        failed = False

        instr = barcode[:instr_len]
        for barcode_chunk in range((int((len(barcode))/instr_len))+int(bool(len(barcode))/instr_len)):
            if '?' not in instr and check_locked_substr(barcode,instr):
                return(instr_len)

            if failed:
                break

            for instr_ind in range(instr_len):
                barcode_ind = (barcode_chunk*instr_len)+instr_ind
                if failed or barcode_ind > len(barcode)-1:
                    break

                if instr[instr_ind] != barcode[barcode_ind] and instr[instr_ind] == '?':
                    instr = instr[:instr_ind] + barcode[barcode_ind] + instr[instr_ind+1:]
                elif instr[instr_ind] != barcode[barcode_ind] != '?':
                    failed = True
                
        if not failed:
            return instr_len


def barcodes():
    barcodes = []
    with open('input.txt', 'r') as file:
        for line in file:
            barcodes.append(line.strip())

    instructionlen_sum = 0
    for barcode in barcodes:
        instructionlen_sum += do_minlen(barcode)

    return instructionlen_sum

        
if __name__ == "__main__":

    # print("check_locked_substr(rgb)",check_locked_substr("rgbrgbrgbr","rgb"))

    # print(do_minlen("rgbrgbrgbr"), "expect: 3")
    # print(do_minlen("?rv"), "expect: 2")
    # print(do_minlen("o??v???y"), "expect: 5")
    # print(do_minlen("??bg?v??"), "expect: 4")
    # print(do_minlen("??b?????"), "expect: 1")
    # print(do_minlen("???"), "expect: 1")

    print(barcodes())
    # 13686 is too high
    # 7262 is too low