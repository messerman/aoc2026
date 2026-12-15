import sys
filename = sys.argv[1]
lines = ['acc = 2026'] + open(filename).read().split('\n') + ['print(acc)']
for i in range(len(lines)):
    lines[i] += ' else acc' if ' if ' in lines[i] else ''
exec('\n'.join(lines))
