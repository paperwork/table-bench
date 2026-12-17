import csv, random, sys
random.seed(7)
rows, wide, out = int(sys.argv[1]), sys.argv[2] in ('wide', 'real'), sys.argv[3]
real = sys.argv[2] == 'real'
first = 'Sara Bilal Faisal Hessa Saad Noura Omar Reem Khalid Lama Yousef Maha Turki Dana Majed'.split()
last = 'Al-Dosari Al-Shammari Al-Ghamdi Al-Otaibi Al-Qahtani Al-Harbi Al-Zahrani Al-Mutairi Al-Anazi Al-Subaie'.split()
ar = 'فيصل الغامدي|حصة العتيبي|سارة الدوسري|سعد القحطاني|نورة الحربي|عمر الزهراني'.split('|')
syl = 'ab ad af ah al am an ar as at ba da fa ha ja ka la ma na ra sa ta wa ya za bi di fi hi ji ki li mi ni ri si ti wi zi bu du fu hu ju ku lu mu nu ru su tu wu zu'.split()
if real:
    first = sorted({(a + b + c).capitalize() for a in syl for b in syl for c in ('d', 'n', 'r', 'm', 'l', 'h', '')})[:4000]
    last = sorted({'Al-' + (a + b + c).capitalize() for a in syl for b in syl for c in ('i', 'ani', 'ari', 'awi', '')})[:3000]
    arf = 'محمد|عبدالله|فيصل|سعد|خالد|سلطان|تركي|ماجد|يوسف|نايف|بندر|فهد|سارة|نورة|حصة|لمى|مها|دانة|ريم|هيا'.split('|')
    arl = 'الغامدي|العتيبي|الدوسري|القحطاني|الحربي|الزهراني|الشمري|المطيري|العنزي|السبيعي|الشهري|البقمي|الرشيدي|الجهني|العمري|الأحمدي|السلمي|الثبيتي|المالكي|الزهراني'.split('|')
def person():
    if not real: return f'{random.choice(first)} {random.choice(last)}'
    return f'{random.choice(first)} {random.choice(first)} {random.choice(first)} {random.choice(last)}'
def arabic():
    if not real: return random.choice(ar)
    return f'{random.choice(arf)} {random.choice(arf)} {random.choice(arf)} {random.choice(arl)}'
def luhn_id():
    d = [random.choice('12')] + [str(random.randint(0, 9)) for _ in range(8)]
    s = 0
    for i, c in enumerate(d):
        n = int(c)
        if i % 2 == 0:
            n *= 2; n = n - 9 if n > 9 else n
        s += n
    return ''.join(d) + str((10 - s % 10) % 10)
def iban():
    bban = '%02d' % random.randint(10, 99) + ''.join(str(random.randint(0, 9)) for _ in range(18))
    num = int(''.join(str(int(c, 36)) for c in bban + 'SA00'))
    return 'SA%02d%s' % (98 - num % 97, bban)
notes = ['Spoke to {n} about the deductible', 'Witness {n} confirmed the rear impact', 'Awaiting IBAN from claimant', 'Garage on King Fahd Road, windscreen, left mirror', 'Called {n} on {p}, no answer']
h = ['Claim No', 'Insured', 'Insured (Arabic)', 'National ID', 'Mobile', 'Email', 'IBAN', 'Plate', 'Amount SAR', 'Note']
extra = ['Policy No', 'Loss Date', 'Report Date', 'City', 'Make', 'Model', 'Year', 'VIN', 'Driver', 'Driver ID', 'Witness', 'Garage', 'Status', 'Adjuster', 'Reserve SAR', 'Paid SAR', 'Deductible', 'Cause', 'Fault %', 'Channel']
with open(out, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(h + (extra if wide else []))
    for i in range(rows):
        n = person(); f1, l1 = n.split()[0], n.split()[-1]
        other = person()
        phone = f'+966 5{random.randint(0,9)} {random.randint(100,999)} {random.randint(1000,9999)}'
        r = [f'CLM-2026-{100000+i}', n, arabic(), luhn_id(), phone, f'{f1.lower()}.{l1.split("-")[1].lower()}{random.randint(1,99)}@example.com', iban(), f'{"".join(random.choice("ABDEGHJKLNRSTUVXZ") for _ in range(3))} {random.randint(1000,9999)}', f'{random.uniform(500,90000):.2f}', random.choice(notes).format(n=other, p=phone)]
        if wide:
            r += [f'POL-{random.randint(10**7,10**8-1)}', f'2026-{random.randint(1,12):02d}-{random.randint(1,28):02d}', f'2026-{random.randint(1,12):02d}-{random.randint(1,28):02d}', random.choice(['Riyadh','Jeddah','Dammam']), random.choice(['Toyota','Hyundai','Nissan']), random.choice(['Camry','Accent','Patrol']), str(random.randint(2012,2026)), ''.join(random.choice('ABCDEFGHJKLMNPRSTUVWXYZ0123456789') for _ in range(17)), other, luhn_id(), person(), random.choice(['Al Jazirah Motors','Abdul Latif Jameel']), random.choice(['Open','Closed','Pending']), random.choice(first), f'{random.uniform(500,90000):.2f}', f'{random.uniform(0,90000):.2f}', str(random.choice([500,1000,2000])), random.choice(['Collision','Theft','Flood']), str(random.choice([0,25,50,100])), random.choice(['App','Branch','Broker'])]
        w.writerow(r)
