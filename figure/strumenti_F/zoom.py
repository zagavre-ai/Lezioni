import sys,cv2,numpy as np
def zoom(path,box,f,out,step=10):
    im=cv2.imread(path); x0,y0,x1,y1=box; c=im[y0:y1,x0:x1]
    c=cv2.resize(c,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC)
    for x in range((x0//step+1)*step,x1,step):
        X=(x-x0)*f; cv2.line(c,(X,0),(X,c.shape[0]),(200,200,255) if x%50 else (120,120,255),1)
        if x%20==0 or f>=6: cv2.putText(c,str(x),(X+1,10),cv2.FONT_HERSHEY_SIMPLEX,0.33,(0,0,200),1)
    for y in range((y0//step+1)*step,y1,step):
        Y=(y-y0)*f; cv2.line(c,(0,Y),(c.shape[1],Y),(200,200,255) if y%50 else (120,120,255),1)
        if y%20==0 or f>=6: cv2.putText(c,str(y),(1,Y-2),cv2.FONT_HERSHEY_SIMPLEX,0.33,(0,0,200),1)
    cv2.imwrite(out,c)
if __name__=='__main__':
    zoom(sys.argv[1],tuple(map(int,sys.argv[2:6])),int(sys.argv[6]),sys.argv[7])
