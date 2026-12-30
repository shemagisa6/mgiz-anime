# pick.py out.jpg slug:1,2,3 slug2:4 ... (shot numbers as on the sheets)
import sys, os; from PIL import Image
P='/tmp/bws-prev/'; L=[]
for a in sys.argv[2:]:
    s,n=a.split(':')
    for k in n.split(','): L.append(f'{P}{s}/work/st/shot_{int(k):04d}.jpg')
im=[Image.open(f) for f in L]; w=480 if im[0].width>im[0].height else 270; h=int(w*im[0].height/im[0].width); c=4 if w==480 else 7
o=Image.new('RGB',(c*w,((len(im)+c-1)//c)*h))
for i,x in enumerate(im): o.paste(x.resize((w,h)),(i%c*w,i//c*h))
o.save(sys.argv[1])
