// Smooth scroll for anchor links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Smooth scroll for links with hash in URL (like #room, #about, etc.)
document.querySelectorAll('a[href*="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        const href = this.getAttribute('href');
        const hashIndex = href.indexOf('#');
        if (hashIndex !== -1) {
            const hash = href.substring(hashIndex);
            const target = document.querySelector(hash);
            if (target) {
                e.preventDefault();
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        }
    });
});

const reveals=document.querySelectorAll(".reveal");
const observer= new IntersectionObserver((entries)=>{
    entries.forEach((entry, i) =>{
        if (entry.isIntersecting){
            setTimeout( () => {
                entry.target.classList.add('visible');
            }, i * 100);
            observer.unobserve(entry.target);
        }
    });
},{threshold:0.1});
reveals.forEach(el => observer.observe(el));

const statNumbers=document.querySelectorAll(".stat-number");
const statsObserver= new IntersectionObserver((entries)=>{
    entries.forEach(entry =>{
        if (entry.isIntersecting){
            entry.target.style.opacity='0';
            setTimeout( () =>{
                entry.target.style.transition = 'opacity 0.6s ease';
                entry.target.style.opacity =  '1';
            },200);
            statsObserver.unobserve(entry.target);
        }
    });
},{threshold:0.5});
statNumbers.forEach(el => statsObserver.observe(el));

