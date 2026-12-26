async function share(){const t=`מאגורה לאקזיט: הרווחתי בסך הכול ${f(S.all)}, עם ${S.ex} אקזיטים ודרגת ${RANK.filter(r=>S.all>=r[0]).pop()[1]}. הבית שלי: ${HOME[S.home].n}. נראה אתכם.`;try{await navigator.clipboard.writeText(t);toast('הועתק. להדביק בקבוצה')}catch(e){dlg(`<h2>להעתקה</h2><p style="user-select:text;-webkit-user-select:text">${t}</p><button class="buy go" data-d="x">סגור</button>`)}}

