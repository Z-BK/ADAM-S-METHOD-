import numpy as np
import matplotlib.pyplot as plt
def f(x,y):
    return (np.cos(x)+1)


def yex(t):
    return (t+np.sin(t)-(np.pi/2)-1)

n=30
T=np.pi/2
h=T/n
t=np.arange(np.pi/2,np.pi,0.01)
x=[0 for i in range(0,n+1)]
y=[0 for i in range(0,n+1)]
x1=[0 for i in range(0,n+1)]
y1=[0 for i in range(0,n+1)]
pr1=[0 for i in range(0,n+1)]

x[0]=x1[0]=np.pi/2
y[0]=0
for i in range (0,n):
    x1[i+1]=x1[i]+h
    y1[i+1]=y1[i]+f(x1[i],y1[i])*h
y[0]=y1[0]
y[1]=y1[1]
y[2]=y1[2]
y[3]=y1[3]
for i in range (0,n):
    x[i+1]=x[i]+h
for i in range (4,n+1):
    y[i]=y[i-1]+((h/24)*(55*f(x[i-1],y[i-1])-59*f(x[i-2],y[i-2])+37*f(x[i-3],y[i-3])-9*f(x[i-4],y[i-4])))
plt.plot(x,y1,'r--',t,yex(t),'b')
plt.title('RESOULUTION D adam ')
plt.xlabel('x')
plt.ylabel('y')
plt.legend(['solution numerique d adam y1(x1)','solution analytique yex(t)'],loc='best')
plt.show()
for i in range(0,n+1):
    
    pr1[i]=abs((yex(x[i])-y[i])/yex(x[i]))*100
print('       x            Adam         yexact        précision %')
for k in range(0,n+1):
    print('%12.3f %12.3f %12.3f %12.3f' %(x1[k],y1[k],yex(x1[k]),pr1[k]))
