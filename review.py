# Independent descending-degree coefficient recurrence, not a bit mask.
L=212595
W=53**3
c=[0]*(L+W); c[0]=1
for a in range(1,53,2):
    u=a**3
    for n in range(len(c)-1,u-1,-1): c[n]+=c[n-u]
assert c[L-1]==0 and min(c[L:])>0
print(f"26 factors: degrees {L} through {len(c)-1} positive; minimum coefficient {min(c[L:])}; previous coefficient zero.")
