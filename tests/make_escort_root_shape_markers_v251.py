from pathlib import Path
import sys,re
for r in map(Path,sys.argv[1:]):
 p=r/'src/escort_scene.h';s=p.read_text();i=s.index('static void escort_root(void)');j=s.index('static void escort_column',i);q=s[i:j]
 q,n=re.subn(r'f_texquad\(r\[j\]\[i\],r\[j\]\[k\],r\[j\+1\]\[i\],r\[j\+1\]\[k\],u0,j&1\?127:64,u1,j&1\?64:127\);','quad(r[j][i],r[j][k],r[j+1][i],r[j+1][k],0xff00ff);',q);assert n==1
 p.write_text(s[:i]+q+s[j:])
