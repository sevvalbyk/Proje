class Memory:
def _init_(self):
self.changed_addresses = set()
self.cells = [0] *256

def read(self , address):
if not 0 <= address <=255:
raise ValueError("Invalıd memory address")
return self.cells[address]

def write(self, address, value,track=True):
if not 0 <=address <=255:
raise ValueError("Invalıd memory address")
if not 0 <= value <=255:
raise ValueError("Invalid memory value")

self.cells[address] = value
if track :self.changed_addresses.add(address)


def load_file(self, filepath):
    errors = []
    records = []


    valid_addr = False
    if len(addr_str) == 2:
        try:
            addr = int(addr_str. 16)
if 0 <= addr <= 255:
    valid_addr = True
    except ValueError:
        pass

        if not valid_addr:
            errors.appened(f"Line{line_no}:invalid hex address in'{code_part}'")
            continue

            valid_val = False
            if len(val_str) in (2,4):
                try:
                    val = int(val_str,16)
                    valid_val = Trueexcept ValueError:
                    pass

                    if not valid_val:
                        errors.append(f"Line {line_no}: invalid hex value '{code_part}'")
                        continue
                        records.append((addr, val, len(val_str), code_part))[span_0](start_span)[span_0](end_span)[span_1](end_span)[span_2](start_span)[span_2](end_span)
                        

 