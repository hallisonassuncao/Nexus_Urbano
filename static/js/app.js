const toggle=document.getElementById("menuToggle"), sidebar=document.getElementById("sidebar");
if(toggle&&sidebar) toggle.addEventListener("click",()=>sidebar.classList.toggle("open"));
document.querySelectorAll(".alert").forEach(el=>setTimeout(()=>{el.style.opacity="0";setTimeout(()=>el.remove(),350)},4500));
const menus=[["notifBtn","notifDropdown"],["userMenuBtn","userDropdown"]].map(([b,d])=>{const btn=document.getElementById(b),panel=document.getElementById(d);return btn&&panel?{btn,panel}:null}).filter(Boolean);
const closeMenus=except=>menus.forEach(m=>{if(m!==except){m.panel.classList.remove("open");m.btn.setAttribute("aria-expanded","false")}});
menus.forEach(m=>m.btn.addEventListener("click",e=>{e.stopPropagation();const open=!m.panel.classList.contains("open");closeMenus(m);m.panel.classList.toggle("open",open);m.btn.setAttribute("aria-expanded",String(open))}));
document.addEventListener("click",e=>{if(!menus.some(m=>m.panel.contains(e.target)))closeMenus()});
document.addEventListener("keydown",e=>{if(e.key==="Escape")closeMenus()});
const sys=document.getElementById("sysStatus"), sysText=document.getElementById("sysStatusText");
if(sys&&sysText){
  const states={ok:["SISTEMA ONLINE","Sistema funcionando normalmente"],warn:["INSTABILIDADE","O servidor respondeu, mas há falha no banco de dados"],off:["SEM CONEXÃO","Não foi possível falar com o servidor"]};
  const setState=st=>{sys.dataset.state=st;sysText.textContent=states[st][0];sys.title=states[st][1]+" · verificado às "+new Date().toLocaleTimeString("pt-BR")};
  const checkStatus=async()=>{
    const ctrl=new AbortController(), timer=setTimeout(()=>ctrl.abort(),5000);
    try{const r=await fetch(sys.dataset.url,{cache:"no-store",signal:ctrl.signal});setState(r.ok?"ok":"warn")}
    catch(e){setState("off")}
    finally{clearTimeout(timer)}
  };
  setInterval(checkStatus,30000);
  window.addEventListener("online",checkStatus);
  window.addEventListener("offline",()=>setState("off"));
  document.addEventListener("visibilitychange",()=>{if(!document.hidden)checkStatus()});
}
