const toggle=document.getElementById("menuToggle"), sidebar=document.getElementById("sidebar");
if(toggle&&sidebar) toggle.addEventListener("click",()=>sidebar.classList.toggle("open"));
document.querySelectorAll(".alert").forEach(el=>setTimeout(()=>{el.style.opacity="0";setTimeout(()=>el.remove(),350)},4500));
