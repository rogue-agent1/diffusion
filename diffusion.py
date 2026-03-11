#!/usr/bin/env python3
"""1D diffusion equation solver."""
import sys, math
n=60; D=0.5; dx=1; dt=0.4; steps=int(sys.argv[1]) if len(sys.argv)>1 else 60
u=[0]*n
for i in range(n//2-3,n//2+4): u[i]=1.0
r=D*dt/dx**2
chars=' ░▒▓█'
for t in range(steps):
    new=[0]*n
    for i in range(1,n-1): new[i]=u[i]+r*(u[i+1]-2*u[i]+u[i-1])
    u=new
    if t%5==0:
        row=''.join(chars[min(int(u[i]*4),len(chars)-1)] for i in range(n))
        print(f"t={t:3d} |{row}|")
