lines=open('index.html',encoding='utf-8').read().splitlines()
target='    <section id="compatibilidad">'
starts=[i for i,l in enumerate(lines) if l.strip()==target.strip()]
print(starts)
i=starts[1]
j=i
while j < len(lines) and lines[j].strip()!='</section>':
    j+=1
j+=1
if j < len(lines) and lines[j].strip()=='':
    j+=1
lines=lines[:i]+lines[j:]
open('index.html','w',encoding='utf-8').write('\n'.join(lines)+'\n')
print('done')
