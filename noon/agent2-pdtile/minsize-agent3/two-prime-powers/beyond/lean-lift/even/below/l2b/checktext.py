# checktext.py -- every decimal number of result.md with four or more places is looked up in the outputs of this folder
# (and in the brief and the texts' numbers listed below); those not found are listed
import re, glob
txt = open('result.md').read()
outs = ''.join(open(f).read() for f in glob.glob('*.out'))
quoted = {'0.016281', '0.190110', '0.99736', '0.03281', '0.011654', '0.24321', '0.24821', '0.24015', '0.23981', '0.21772',
          '0.16947', '0.6849', '3.14159'}
nums = sorted(set(re.findall(r'\d+\.\d{4,}', txt)))
missing = [x for x in nums if x not in outs and x not in quoted]
print('decimal numbers with four or more places:', len(nums), '; not found in an output of this folder nor among the quoted ones:', missing)
ints = sorted(set(re.findall(r'\b\d{5,}\b', txt)), key=int)
missing2 = [x for x in ints if x not in outs]
print('whole numbers of five or more digits:', len(ints), '; not found in an output:', missing2)
