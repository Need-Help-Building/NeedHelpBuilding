import sys, glob
from PIL import Image
mid=sys.argv[1]
files=sorted(glob.glob(f'previews/{mid}/p*.png'))
W,H=380,537; cols=6
rows=(len(files)+cols-1)//cols
im=Image.new('RGB',(cols*(W+10)+10, rows*(H+10)+10),(90,90,90))
for i,f in enumerate(files):
    im.paste(Image.open(f).convert('RGB').resize((W,H)),(10+(i%cols)*(W+10),10+(i//cols)*(H+10)))
im.save(f'previews/sheet{mid}.png')
