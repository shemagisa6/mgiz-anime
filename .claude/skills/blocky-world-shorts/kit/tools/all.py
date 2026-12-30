# all.py out slug... : every shot of the stories, 6 per row (16:9) or 9 per row (9:16)
import sys, glob; from PIL import Image
f=[]
for s in sys.argv[2:]: f+=sorted(glob.glob(f'/tmp/bws-prev/{s}/work/st/shot_*.jpg'))
im=[Image.open(x) for x in f]; w,c=(384,5) if im[0].width>im[0].height else (240,8); h=int(w*im[0].height/im[0].width)
o=Image.new('RGB',(c*w,((len(im)+c-1)//c)*h))
for i,x in enumerate(im): o.paste(x.resize((w,h),Image.LANCZOS),(i%c*w,i//c*h))
o.save(sys.argv[1],quality=88); print(o.size,len(im))
