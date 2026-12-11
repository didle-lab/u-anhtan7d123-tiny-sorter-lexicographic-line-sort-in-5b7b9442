import os
n=os.listdir('/input')[0]
open('/output/'+n[:-2]+'out','wb').write(
b'\n'.join(sorted(open('/input/'+n,'rb').read().split(b'\n'))[1:])+b'\n')