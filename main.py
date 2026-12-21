import glob,re
p=glob.glob('/input/*.in')[0]
s=open(p,'rb').read().strip()
o=b''.join(c+str(len(r)+1).encode() for c,r in re.findall(rb'([a-z])(\1*)',s))
open(p.replace('/input/','/output/')[:-3]+'.out','wb').write(o+b'\n')





