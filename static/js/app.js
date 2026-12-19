const toggle=document.getElementById("menuToggle"), sidebar=document.getElementById("sidebar");
if(toggle&&sidebar) toggle.addEventListener("click",()=>sidebar.classList.toggle("open"));
document.querySelectorAll(".alert").forEach(el=>setTimeout(()=>{el.style.opacity="0";setTimeout(()=>el.remove(),350)},4500));
const userBtn=document.getElementById("userMenuBtn"), userDrop=document.getElementById("userDropdown");
if(userBtn&&userDrop){const setOpen=o=>{userDrop.classList.toggle("open",o);userBtn.setAttribute("aria-expanded",o)};
userBtn.addEventListener("click",e=>{e.stopPropagation();setOpen(!userDrop.classList.contains("open"))});
document.addEventListener("click",e=>{if(!userDrop.contains(e.target))setOpen(false)});
document.addEventListener("keydown",e=>{if(e.key==="Escape")setOpen(false)});}
