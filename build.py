import re,os
s=open('ui.html').read()
def g(n):
    t=open(n+'.js').read().strip()
    if n=='p_share':
        t=re.sub(r"const t=`[^`]*`","const t=`${S.name} במאגורה לאקזיט: ${f(S.all)} בסך הכול, גר ב: ${HOME[S.home].n}. הקוד שלי לטבלה:\\\\n${myCode()}`",t)
        t=t.replace("toast('הועתק. להדביק בקבוצה')","toast('הקוד הועתק. להדביק בקבוצה')").replace('user-select:text;-webkit','overflow-wrap:anywhere;user-select:text;-webkit').replace("${t}</p>","${esc(t)}</p>")
    if n=='p_sw': t=t.replace("txt('+'.slice(1)+f(v)","txt(f(v)")
    return t
s=re.sub(r'@@(\w+)@@',lambda m:g(m[1]),s)
open('index.html','w').write(s)
