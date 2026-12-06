from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/truetype/liberation/LiberationSans-"
S=3  # supersample
def font(sz,b=False): return ImageFont.truetype(F+("Bold" if b else "Regular")+".ttf",int(sz*S))
INK=(43,33,24);G1=(235,235,235);G2=(200,200,200);G3=(150,150,150);TEAL=(31,92,107);ACC=(31,92,107);SOFT=(230,240,242)
class C:
    def __init__(s,d,ox,oy): s.d=d;s.ox=ox;s.oy=oy
    def R(s,x,y,w,h,fill=None,out=INK,wd=1.5,r=4,dash=False):
        X,Y=(s.ox+x)*S,(s.oy+y)*S
        if dash:
            s.d.rounded_rectangle([X,Y,X+w*S,Y+h*S],r*S,fill=fill)
            n=int(max(w,h)/6)
            for i in range(0,int(w),8): s.d.line([X+i*S,Y,X+min(i+4,w)*S,Y],fill=out,width=int(wd*S));s.d.line([X+i*S,Y+h*S,X+min(i+4,w)*S,Y+h*S],fill=out,width=int(wd*S))
            for i in range(0,int(h),8): s.d.line([X,Y+i*S,X,Y+min(i+4,h)*S],fill=out,width=int(wd*S));s.d.line([X+w*S,Y+i*S,X+w*S,Y+min(i+4,h)*S],fill=out,width=int(wd*S))
        else: s.d.rounded_rectangle([X,Y,X+w*S,Y+h*S],r*S,fill=fill,outline=out,width=int(wd*S))
    def T(s,x,y,t,sz=9,b=False,col=INK,anchor="la"):
        s.d.text(((s.ox+x)*S,(s.oy+y)*S),t,font=font(sz,b),fill=col,anchor=anchor)
    def TC(s,x,y,w,h,t,sz=9,b=False,col=INK):
        lines=t.split("\n");lh=sz*1.25;y0=y+h/2-lh*len(lines)/2
        for i,l in enumerate(lines): s.T(x+w/2,y0+i*lh+lh/2,l,sz,b,col,"mm")
    def L(s,x1,y1,x2,y2,col=INK,wd=1.2): s.d.line([(s.ox+x1)*S,(s.oy+y1)*S,(s.ox+x2)*S,(s.oy+y2)*S],fill=col,width=int(wd*S))
    def IMG(s,x,y,w,h,lab="Hình",sz=8):
        s.R(x,y,w,h,fill=G1,out=G3,wd=1.2);s.L(x,y,x+w,y+h,G2,1);s.L(x+w,y,x,y+h,G2,1)
        if lab: 
            tw=len(lab)*sz*0.55+10;s.R(x+w/2-tw/2,y+h/2-sz*0.9,tw,sz*1.8,fill=(255,255,255),out=G2,wd=.8,r=3);s.TC(x+w/2-tw/2,y+h/2-sz*0.9,tw,sz*1.8,lab,sz,False,(90,90,90))
    def LINES(s,x,y,w,n=3,gap=7,last=.6):
        for i in range(n): s.R(x,y+i*gap,w*(last if i==n-1 else 1),3.2,fill=G2,out=G2,wd=0,r=1.5)
    def BTN(s,x,y,w,h,t,sz=8,pri=False):
        s.R(x,y,w,h,fill=(TEAL if pri else (255,255,255)),out=TEAL if pri else INK,wd=1.4,r=h/2.6);s.TC(x,y,w,h,t,sz,True,(255,255,255) if pri else INK)
    def PIN(s,x,y,n):
        s.d.ellipse([(s.ox+x-6)*S,(s.oy+y-6)*S,(s.ox+x+6)*S,(s.oy+y+6)*S],fill=(214,90,49));s.T(x,y,str(n),7.5,True,(255,255,255),"mm")

DW,DH=640,400; MW,MH=200,400
def frame(c,w,h,mobile,prog=True,nav=("Quay lại","Tiếp tục"),navlock=False,title=None):
    c.R(0,0,w,h,fill=(255,255,255),out=INK,wd=2,r=10 if mobile else 8)
    # top bar
    c.R(0,0,w,22,fill=SOFT,out=INK,wd=0,r=0); c.L(0,22,w,22,G3,1)
    for i,col in enumerate([(150,150,150)]*3): c.d.ellipse([(c.ox+8+i*10)*S,(c.oy+8)*S,(c.ox+14+i*10)*S,(c.oy+14)*S],fill=col)
    if prog:
        pw=(w-120) if not mobile else (w-96); px=w/2-pw/2+(0 if not mobile else -8); c.R(px,8,pw,6,fill=G1,out=G3,wd=.8,r=3);c.R(px,8,pw*.4,6,fill=TEAL,out=TEAL,wd=0,r=3)
    c.T(w-8,11,"Thoát",7,True,INK,"rm")
    if nav:
        ny=h-30; c.L(0,ny,w,ny,G3,1)
        if nav[0]: c.BTN(10,ny+6,64 if not mobile else 56,18,nav[0],7)
        if nav[1]: c.BTN(w-(74 if not mobile else 66),ny+6,64 if not mobile else 56,18,nav[1],7,True)
        if navlock: c.T(w/2,ny+15,"Tiếp tục khóa" if not mobile else "khóa",6.5,False,(214,90,49),"mm")
def H(c,x,y,w,t,sz=11): c.T(x,y,t,sz,True)

# ---- screens: fn(c,w,h,m)
def s_intro_story(c,w,h,m):  # INTRO-S01: hoạt ảnh 4 khung + câu hỏi + 2 nút + phản hồi
    frame(c,w,h,m,nav=(None,"Tiếp tục"),navlock=True)
    top=30; ah=(h-30-36)*.58 if not m else 118
    c.R(8,top,w-16,ah,fill=(250,250,250),out=G3,wd=1,dash=True)
    n=4;gap=5;cw=(w-16-10-(n-1)*gap)/n if not m else (w-16-10-gap)/2
    if not m:
        for i in range(n):
            x=13+i*(cw+gap);c.IMG(x,top+5,cw,ah-10,f"Khung {i+1}",7)
    else:
        ch=(ah-10-gap)/2
        for i in range(n):
            x=13+(i%2)*(cw+gap);y=top+5+(i//2)*(ch+gap);c.IMG(x,y,cw,ch,f"Khung {i+1}",6.5)
    c.R(w-52,top+3,46,14,fill=(255,255,255),out=INK,wd=1.2,r=7);c.TC(w-52,top+3,46,14,"0:00 → 0:08",6,True)
    c.PIN(w-56,top+3,1)
    y=top+ah+8
    c.R(8,y,w-16,24 if not m else 34,fill=SOFT,out=TEAL,wd=1.2);c.TC(8,y,w-16,24 if not m else 34,"Tú rửa tay như vậy đã sạch chưa?",8.5,True);c.PIN(12,y,2)
    y+=(24 if not m else 34)+8
    if not m:
        bw=(w-16-10)/2; c.BTN(8,y,bw,22,"Sạch rồi",8);c.BTN(18+bw,y,bw,22,"Chưa sạch",8);y+=30
    else:
        c.BTN(8,y,w-16,20,"Sạch rồi",8);c.BTN(8,y+25,w-16,20,"Chưa sạch",8);y+=52
    c.PIN(12,y-(30 if not m else 52),3)
    c.R(8,y,w-16,h-30-y-4 if not m else h-30-y-4,fill=(255,246,221),out=(200,160,60),wd=1.2,dash=True);c.TC(8,y,w-16,h-30-y-4,"Hộp phản hồi\n(hiện sau khi chọn)",7.5,False,(120,90,20));c.PIN(12,y,4)
def s_cover(c,w,h,m):
    frame(c,w,h,m,nav=(None,"Bắt đầu"),prog=False)
    c.IMG(0+8,30,w-16,(h-70)*.45 if not m else 120,"Ảnh nền / nhân vật",8)
    y=30+((h-70)*.45 if not m else 120)+10
    c.T(w/2,y+8,"TÊN KHÓA HỌC",13 if not m else 11,True,INK,"mm");c.LINES(w/2-60,y+24,120,2,7,.7)
    c.R(w/2-50,y+46,100,14,fill=G1,out=G3,wd=1,r=7);c.TC(w/2-50,y+46,100,14,"20 phút · 5 bài",7)
def s_content(c,w,h,m):
    frame(c,w,h,m)
    H(c,12,32,w-24,"Tiêu đề màn hình (1 ý chính)",10 if m else 11)
    if not m:
        c.LINES(12,56,(w-24)*.46,8,8);c.R(12,138,(w-24)*.46,40,fill=(255,246,221),out=(200,160,60),wd=1.2);c.TC(12,138,(w-24)*.46,40,"Ghi nhớ / mẹo (hộp nhấn mạnh)",8)
        c.IMG(12+(w-24)*.5,56,(w-24)*.5,(h-100)*.9,"Hình minh họa",9)
    else:
        c.IMG(10,52,w-20,100,"Hình minh họa",8);c.LINES(10,162,w-20,6,8);c.R(10,214,w-20,34,fill=(255,246,221),out=(200,160,60),wd=1.2);c.TC(10,214,w-20,34,"Ghi nhớ / mẹo",7.5)
def s_click(c,w,h,m):
    frame(c,w,h,m,navlock=True)
    H(c,12,32,w-24,"Tiêu đề: bấm từng thẻ để xem",10 if m else 11)
    cols=3 if not m else 2; rows=2 if not m else 3; gx=8
    cw=(w-24-(cols-1)*gx)/cols; ch=((h-100)-(rows-1)*gx)/rows if not m else ((h-120)-(rows-1)*gx)/rows
    k=1
    for r in range(rows):
        for q in range(cols):
            x=12+q*(cw+gx);y=56+r*(ch+gx);c.R(x,y,cw,ch,fill=(255,255,255),out=INK,wd=1.4,r=6);c.d.ellipse([(c.ox+x+6)*S,(c.oy+y+6)*S,(c.ox+x+22)*S,(c.oy+y+22)*S],fill=TEAL);c.T(x+14,y+14,str(k),8,True,(255,255,255),"mm");c.LINES(x+8,y+30,cw-16,2,7,.7);c.T(x+cw-8,y+ch-9,"đã xem" if k==1 else "",6,False,(60,130,80),"rm");k+=1
def s_quiz(c,w,h,m):
    frame(c,w,h,m,navlock=True)
    c.T(12,32,"Câu 2 / 5",7,True,(100,100,100))
    c.R(10,44,w-20,34 if not m else 46,fill=SOFT,out=TEAL,wd=1.2);c.TC(10,44,w-20,34 if not m else 46,"Nội dung câu hỏi (tình huống ngắn)",8.5,True)
    oy=88 if not m else 100; oh=22
    for i,l in enumerate("ABCD"):
        y=oy+i*(oh+6);c.R(10,y,w-20,oh,fill=(255,255,255),out=INK,wd=1.3,r=6);c.d.ellipse([(c.ox+16)*S,(c.oy+y+4)*S,(c.ox+30)*S,(c.oy+y+18)*S],outline=INK,width=int(1.3*S));c.T(23,y+11,l,7,True,INK,"mm");c.R(38,y+9,(w-70)*.6,3.2,fill=G2,out=G2,wd=0,r=1.5)
    y=oy+4*(oh+6)+2;fh=h-30-y-6
    c.R(10,y,w-20,fh,fill=(255,246,221),out=(200,160,60),wd=1.2,dash=True);c.TC(10,y,w-20,fh,"Phản hồi đúng / sai + giải thích",7.5,False,(120,90,20))
def s_branch(c,w,h,m):
    frame(c,w,h,m,navlock=False,nav=(None,None))
    bh=(h-30-8)
    if not m:
        c.IMG(8,30,200,bh-8,"Nhân vật / bối cảnh",9)
        c.R(218,34,w-226,56,fill=(255,255,255),out=INK,wd=1.4,r=10);c.TC(218,34,w-226,56,"Lời thoại / tình huống\n“Khách hàng nói rằng…”",8.5)
        c.T(218,100,"Bạn sẽ làm gì?",8.5,True)
        for i in range(3): c.BTN(218,116+i*34,w-226,26,f"Lựa chọn {'ABC'[i]}",8);c.T(w-14,129+i*34,"→ M?-S??",6.5,False,(214,90,49),"rm")
    else:
        c.IMG(8,30,w-16,110,"Nhân vật / bối cảnh",8);c.R(8,148,w-16,52,fill=(255,255,255),out=INK,wd=1.4,r=10);c.TC(8,148,w-16,52,"Lời thoại / tình huống",8)
        for i in range(3): c.BTN(8,212+i*40,w-16,32,f"Lựa chọn {'ABC'[i]}",8)
def s_dnd(c,w,h,m):
    frame(c,w,h,m,navlock=True)
    H(c,12,32,w-24,"Kéo mục vào đúng nhóm",10 if m else 11)
    n=4
    if not m:
        for i in range(n): c.R(12+i*78,58,70,24,fill=(255,255,255),out=INK,wd=1.4,r=12);c.TC(12+i*78,58,70,24,f"Mục {i+1}",8)
        zw=(w-24-12)/2
        for i in range(2): c.R(12+i*(zw+12),100,zw,h-30-108-8,fill=(250,250,250),out=TEAL,wd=1.4,dash=True);c.TC(12+i*(zw+12),100,zw,26,f"Nhóm {'AB'[i]}",9,True,TEAL)
    else:
        for i in range(n): c.R(10+(i%2)*88,54+(i//2)*30,80,24,fill=(255,255,255),out=INK,wd=1.4,r=12);c.TC(10+(i%2)*88,54+(i//2)*30,80,24,f"Mục {i+1}",8)
        for i in range(2): c.R(10,122+i*100,w-20,92,fill=(250,250,250),out=TEAL,wd=1.4,dash=True);c.TC(10,122+i*100,w-20,24,f"Nhóm {'AB'[i]}",8.5,True,TEAL)
def s_order(c,w,h,m):
    frame(c,w,h,m,navlock=True)
    H(c,12,32,w-24,"Sắp xếp các bước theo đúng thứ tự",10 if m else 11)
    n=5
    for i in range(n):
        y=58+i*((h-100)/n); hh=(h-100)/n-6
        c.R(12,y,w-24,hh,fill=(255,255,255),out=INK,wd=1.3,r=6);c.T(22,y+hh/2,str(i+1),8,True,TEAL,"mm");c.R(34,y+hh/2-1.6,(w-90)*.6,3.2,fill=G2,out=G2,wd=0,r=1.5);c.L(w-24,y+hh/2-6,w-24,y+hh/2+6,G3,1.6);c.L(w-24,y+hh/2-6,w-27,y+hh/2-3,G3,1.6);c.L(w-24,y+hh/2-6,w-21,y+hh/2-3,G3,1.6);c.L(w-24,y+hh/2+6,w-27,y+hh/2+3,G3,1.6);c.L(w-24,y+hh/2+6,w-21,y+hh/2+3,G3,1.6)
def s_hotspot(c,w,h,m):
    frame(c,w,h,m,navlock=True)
    H(c,12,32,w-24,"Tìm các lỗi trong hình",10 if m else 11);c.T(w-12,36,"Đã tìm: 1 / 3",7.5,True,TEAL,"ra")
    ih=h-100; c.IMG(12,52,w-24,ih,"Hình hiện trường",9)
    for (fx,fy) in [(.28,.4),(.6,.62),(.78,.3)][:3]: c.d.ellipse([(c.ox+12+(w-24)*fx-10)*S,(c.oy+52+ih*fy-10)*S,(c.ox+12+(w-24)*fx+10)*S,(c.oy+52+ih*fy+10)*S],outline=(214,90,49),width=int(1.6*S))
def s_video(c,w,h,m):
    frame(c,w,h,m,navlock=True)
    vh=(h-30-30-38) if not m else 150
    c.IMG(10,30,w-20,vh,"Video",10)
    y=30+vh+4;c.R(10,y,w-20,7,fill=G1,out=G3,wd=.8,r=3);c.R(10,y,(w-20)*.45,7,fill=TEAL,out=TEAL,wd=0,r=3);c.d.ellipse([(c.ox+10+(w-20)*.45-4)*S,(c.oy+y-1)*S,(c.ox+10+(w-20)*.45+4)*S,(c.oy+y+8)*S],fill=(214,90,49))
    c.T(10+(w-20)*.45,y+12,"Điểm dừng: câu hỏi nhanh",7,True,(214,90,49),"ma")
    if m: c.LINES(10,y+34,w-20,4,8)
def s_result(c,w,h,m):
    frame(c,w,h,m,nav=("Làm lại","Hoàn thành"),prog=False)
    c.d.ellipse([(c.ox+w/2-38)*S,(c.oy+44)*S,(c.ox+w/2+38)*S,(c.oy+120)*S],fill=SOFT,outline=TEAL,width=int(2*S));c.TC(w/2-38,44,76,76,"85%",16,True,TEAL)
    c.T(w/2,136,"Bạn đã đạt yêu cầu!",11 if not m else 9.5,True,INK,"mm")
    if not m:
        for i in range(3): c.R(60+i*170,160,150,60,fill=(255,255,255),out=INK,wd=1.3,r=6);c.TC(60+i*170,160,150,60,f"Mục tiêu {i+1}\nĐạt",8.5)
        c.LINES(120,240,w-240,3,8)
    else:
        for i in range(3): c.R(10,158+i*40,w-20,32,fill=(255,255,255),out=INK,wd=1.3,r=6);c.TC(10,158+i*40,w-20,32,f"Mục tiêu {i+1}  ·  Đạt",8)
def s_s03(c,w,h,m):  # mẫu trong template: 6 thẻ bước
    frame(c,w,h,m,navlock=True)
    H(c,12,32,w-24,"Rửa tay đúng cách chỉ mất 20 giây",10 if m else 11)
    cols=3 if not m else 2; rows=2 if not m else 3; gx=8
    cw=(w-24-(cols-1)*gx)/cols; ch=((h-100)-(rows-1)*gx)/rows if not m else ((h-120)-(rows-1)*gx)/rows
    names=["Làm ướt tay","Xoa xà phòng","Chà lòng bàn tay","Chà mu bàn tay","Chà kẽ ngón","Xả sạch & lau"]
    k=0
    for r in range(rows):
        for q in range(cols):
            x=12+q*(cw+gx);y=56+r*(ch+gx);c.R(x,y,cw,ch,fill=(255,255,255),out=INK,wd=1.4,r=6)
            c.d.ellipse([(c.ox+x+6)*S,(c.oy+y+6)*S,(c.ox+x+22)*S,(c.oy+y+22)*S],fill=TEAL);c.T(x+14,y+14,str(k+1),8,True,(255,255,255),"mm")
            c.IMG(x+26,y+6,cw-32,ch-26,"Hình",6.5);c.T(x+cw/2,y+ch-12,names[k],7 if not m else 6.5,True,INK,"mm");k+=1
LIB=[("Mở đầu khóa học",s_cover),("Nội dung + hình minh họa",s_content),("Click khám phá (thẻ)",s_click),("Trắc nghiệm / quiz",s_quiz),("Tình huống rẽ nhánh",s_branch),("Kéo thả / phân loại",s_dnd),("Sắp xếp quy trình",s_order),("Tìm lỗi trên hình",s_hotspot),("Video có điểm dừng",s_video),("Kết quả / tổng kết",s_result)]
def render(fn,mobile_gap=24,pad=6):
    W=DW+mobile_gap+MW+2*pad;H_=DH+2*pad
    im=Image.new("RGB",(W*S,H_*S),(255,255,255));d=ImageDraw.Draw(im)
    a=C(d,pad,pad);fn(a,DW,DH,False);b=C(d,pad+DW+mobile_gap,pad);fn(b,MW,MH,True)
    a.T(DW/2,DH+2,"",1);return im
def down(im,wpx): return im.resize((wpx,int(im.height*wpx/im.width)),Image.LANCZOS)
if __name__=="__main__":
    import sys
    out="./output/"
    down(render(s_intro_story),1700).save(out+"intro_s01.png")
    down(render(s_s03),1700).save(out+"m1b1s03.png")
    # library sheet
    items=LIB; cw=(DW+24+MW+12); 
    cols=2; cellW=cw+40; cellH=DH+12+44
    rows=(len(items)+1)//2
    sheetW=cols*cellW+40; sheetH=rows*cellH+110
    sh=Image.new("RGB",(sheetW*S,sheetH*S),(247,246,242));d=ImageDraw.Draw(sh);c=C(d,0,0)
    c.T(24,20,"THƯ VIỆN WIREFRAME E-LEARNING",20,True,TEAL);c.T(24,52,"Mỗi loại màn có bản máy tính (trái) và điện thoại (phải). Khung xám = hình/ảnh, nét đứt = vùng thả hoặc hộp phản hồi, chấm cam = điểm cần lưu ý.",9.5,False,(90,90,90))
    for i,(t,fn) in enumerate(items):
        r,q=divmod(i,cols);x=20+q*cellW;y=90+r*cellH
        c.T(x,y,f"{i+1:02d}  {t}",11.5,True,INK)
        im=render(fn,24,0);sh.paste(im,(int((x)*S),int((y+22)*S)))
    down(sh,2600).save(out+"library_sheet.png")
    for i,(t,fn) in enumerate(items): down(render(fn),1700).save(out+f"wf_{i+1:02d}.png")
    print("ok")
