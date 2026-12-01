lines=open('index.html',encoding='utf-8').read().splitlines()
needle='compatibilidad">Compatibilidad'
idxs=[i for i,l in enumerate(lines) if needle in l]
print(idxs)
if len(idxs)>1:
    del lines[idxs[1]]
open('index.html','w',encoding='utf-8').write('\n'.join(lines)+'\n')
print('done')
