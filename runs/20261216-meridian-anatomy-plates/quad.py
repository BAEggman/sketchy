# quad.py <out.png> <TL> <TR> <BL> <BR> : 사분면 캡처 넷(자홍 바탕)을 잘라 1360x765 로 맞춰 2720x1530 으로 붙임
import sys, numpy as np
from PIL import Image
R='/tmp/claude-tool-results/bfdd413f-6e17-55cc-b54d-fba498e69956/mcp-claude-in-chrome-blob-'
def trim(p):
    im=np.array(Image.open(R+p+'.png').convert('RGB')).astype(int)
    mag=(im[...,0]>200)&(im[...,1]<90)&(im[...,2]>200)
    cols=np.where(mag.mean(0)<0.5)[0]; rows=np.where(mag.mean(1)<0.5)[0]
    c=im[rows.min():rows.max()+1, cols.min():cols.max()+1].astype('uint8')
    # 가장자리 자홍 섞인 한 줄씩 더 깎음
    c=c[1:-1,1:-1]
    return Image.fromarray(c)
out=Image.new('RGB',(2720,1530))
for i,p in enumerate(sys.argv[2:6]):
    t=trim(p); print(p[-6:], t.size, round(t.size[0]/t.size[1],4))
    out.paste(t.resize((1360,765),Image.LANCZOS),((i%2)*1360,(i//2)*765))
out.save(sys.argv[1]); out.resize((1360,765)).save(sys.argv[1].replace('.png','_v.jpg'),quality=85)
