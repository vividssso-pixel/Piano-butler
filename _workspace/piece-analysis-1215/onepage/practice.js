/* the ⋯ button of the control row on a phone: Beat, Click, Count, Count-in and Loop */
(function(){var w=document.querySelector('.tgw');if(!w)return;var b=w.querySelector('.cmore');function set(on){w.classList.toggle('open',on);b.setAttribute('aria-expanded',on)}
b.addEventListener('click',function(){set(!w.classList.contains('open'))});document.addEventListener('click',function(e){if(!w.contains(e.target))set(false)});document.addEventListener('keydown',function(e){if(e.key==='Escape')set(false)})})();
