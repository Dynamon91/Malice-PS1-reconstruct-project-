from pathlib import Path
import sys
for mode,r in zip(('neutral','dark','bright'),map(Path,sys.argv[1:])):
 p=r/'src/day_alice_model.h';s=p.read_text()
 if mode=='neutral':
  s=s.replace('moon_cloth6[i]=clamp((mul(x,icos(a))+mul(z,isin(a)))*3/4,-16,16);','moon_cloth6[i]=0;').replace('moon_cloth8[i]=clamp((mul(x,icos(a))+mul(z,isin(a)))*3/4,-16,16);','moon_cloth8[i]=0;').replace('moon_cloth_front=clamp(z*3/4,-16,16);','moon_cloth_front=0;')
 else:
  tint=3 if mode=='dark' else 250;light=0 if mode=='dark' else 238
  s=s.replace('if(moon_mode)shade+=moon_cloth6[i];',f'if(moon_mode)shade={tint};').replace('if(moon_mode)shade+=moon_cloth8[k];',f'if(moon_mode)shade={tint};')
  s=s.replace('132+(moon_mode?moon_cloth_front:0)',f'(moon_mode?{tint}:132)').replace('130+(moon_mode?moon_cloth_front:0)',f'(moon_mode?{tint}:130)')
  s=s.replace('light=clamp(light+2*moon_cloth6[i],80,238);',f'light={light};')
 p.write_text(s)
