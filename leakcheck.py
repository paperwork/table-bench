import csv, sys, collections
src, out = sys.argv[1], sys.argv[2]
pii = ['Insured','Insured (Arabic)','National ID','Mobile','Email','IBAN','Plate','VIN','Driver','Driver ID','Witness','Adjuster','Policy No','Garage']
leaks, seen, rows, kept = collections.Counter(), collections.Counter(), 0, collections.Counter()
with open(src, encoding='utf-8', newline='') as a, open(out, encoding='utf-8', newline='') as b:
    ra, rb = csv.reader(a), csv.reader(b)
    h = next(ra); hb = next(rb); assert h == hb
    idx = {c: h.index(c) for c in pii if c in h}
    for x, y in zip(ra, rb):
        rows += 1
        line = ','.join(y)
        for c, i in idx.items():
            seen[c] += 1
            if x[i] and x[i] in line: leaks[c] += 1
        for c in h:
            i = h.index(c)
            if x[i] == y[i]: kept[c] += 1
print('rows', rows)
for c in idx: print(f'{c:18} leaked {leaks[c]:>8} / {seen[c]}')
print('cells left unchanged per column:', {c: kept[c] for c in h})
