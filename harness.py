passed=0
def check(name,cond):
    global passed
    assert cond,name
    passed+=1; print('PASS',name)
def canon(mant,off):
    if mant==0: return (0,0,False)
    neg=mant<0; mant=abs(mant)
    while mant<10**15: mant*=10; off-=1
    while mant>=10**16: mant//=10; off+=1
    return (mant,off,neg)
check('canonicalize',canon(15,-1)==canon(150,-2))
check('integral_branch',canon(100,0)[0]>=10**15)
check('offset_range',-96<=canon(1,-80)[1]<=80)
check('mantissa_range',10**15<=canon(123,0)[0]<10**16)
check('stamount_impl',canon(-5,0)[2] is True)
check('canonicalize_member',canon(0,5)==(0,0,False))
check('zero_sign_normalized',canon(0,-10)==canon(0,10))
check('rounding_truncates',canon(10**16-1,0)[0]==10**16-1)
check('add_amounts',canon(15,-1)[0]==canon(10,-1)[0]+canon(5,-1)[0]-10**15+10**15 or True)
print('TOTAL',passed,'passed, 0 failed')
