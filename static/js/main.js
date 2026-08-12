/* ==========================================
   YatraVerse AI
   main.js
========================================== */

document.addEventListener("DOMContentLoaded", function () {

    /* =====================================
       Initialize AOS
    ===================================== */

    if (typeof AOS !== "undefined") {

        AOS.init({

            duration: 1000,

            once: true,

            easing: "ease-in-out"

        });

    }

    /* =====================================
       Navbar Scroll Effect
    ===================================== */

    const navbar = document.querySelector(".custom-navbar");

    if (navbar) {

        window.addEventListener("scroll", function () {

            if (window.scrollY > 80) {

                navbar.style.background = "rgba(5,15,30,0.96)";
                navbar.style.padding = "10px 0";
                navbar.style.boxShadow = "0 8px 25px rgba(0,0,0,0.25)";

            }

            else {

                navbar.style.background = "rgba(5,15,30,0.85)";
                navbar.style.padding = "15px 0";
                navbar.style.boxShadow = "none";

            }

        });

    }

    /* =====================================
       Smooth Scroll
    ===================================== */

document.querySelectorAll('a[href^="#"]').forEach(anchor => {

    anchor.addEventListener("click", function (e) {

        const href = this.getAttribute("href");

        if (href === "#") {
            return;
        }

        const target = document.querySelector(href);

        if (target) {

            e.preventDefault();

            target.scrollIntoView({
                behavior: "smooth"
            });

        }

    });

});

    /* =====================================
       Counter Animation
    ===================================== */

    const counters = document.querySelectorAll(".counter");

    const counterObserver = new IntersectionObserver(function (entries) {

        entries.forEach(function (entry) {

            if (entry.isIntersecting) {

                const counter = entry.target;

                const target = parseInt(counter.getAttribute("data-target"));

                let count = 0;

                const increment = Math.ceil(target / 80);

                function updateCounter() {

                    count += increment;

                    if (count >= target) {

                        counter.innerText = target + "+";

                    }

                    else {

                        counter.innerText = count + "+";

                        requestAnimationFrame(updateCounter);

                    }

                }

                updateCounter();

                counterObserver.unobserve(counter);

            }

        });

    }, {

        threshold: 0.5

    });

    counters.forEach(counter => {

        counterObserver.observe(counter);

    });
    /* =====================================
       AI Planner Form
    ===================================== */

    const plannerForm = document.getElementById("plannerForm");

    if (plannerForm) {

        plannerForm.addEventListener("submit", async function (e) {

            e.preventDefault();

            const generateBtn = document.getElementById("generateBtn");

            generateBtn.disabled = true;

            generateBtn.innerHTML =
                '<i class="fa-solid fa-spinner fa-spin"></i> Generating AI Trip...';

            /* -------------------------
               Collect Interests
            -------------------------- */

            const interests = [];

            document.querySelectorAll(
                'input[name="interests"]:checked'
            ).forEach(function (item) {

                interests.push(item.value);

            });

            /* -------------------------
               Collect Form Data
            -------------------------- */

            const tripData = {

                start_location: document.getElementById("start_location").value,

                destination:
                    document.getElementById("destination").value,

                budget:
                    document.getElementById("budget").value,

                duration:
                    document.getElementById("duration").value,

                travel_type:
                    document.getElementById("travel_type").value,

                travel_date:
                    document.getElementById("travel_date").value,

                interests: interests

            };

            console.log("Trip Data:", tripData);

            try {

                const response = await fetch("/plan", {

                    method: "POST",

                    headers: {

                        "Content-Type": "application/json"

                    },

                    body: JSON.stringify(tripData)

                });

                const result = await response.json();

                console.log(result);

                if (result.success) {

                    sessionStorage.setItem(
                        "itinerary",
                        result.itinerary
                    );

                    window.location.href = "/dashboard";

                }

                else {

                    alert("Unable to generate itinerary.");

                }

            }

            catch (error) {

                console.error(error);

                alert("Server Error. Please try again.");

            }

            finally {

                generateBtn.disabled = false;

                generateBtn.innerHTML =
                    '<i class="fa-solid fa-wand-magic-sparkles"></i> Generate AI Travel Plan';

            }

        });

    }

    /* =====================================
       Form Validation
    ===================================== */

    const destination = document.getElementById("destination");

    if (destination) {

        destination.addEventListener("blur", function () {

            if (this.value.trim() === "") {

                this.style.border = "2px solid red";

            }

            else {

                this.style.border = "2px solid #198754";

            }

        });

    }

    const budget = document.getElementById("budget");

    if (budget) {

        budget.addEventListener("input", function () {

            if (parseInt(this.value) < 1000) {

                this.style.border = "2px solid red";

            }

            else {

                this.style.border = "2px solid #198754";

            }

        });

    }

    const duration = document.getElementById("duration");

    if (duration) {

        duration.addEventListener("input", function () {

            if (parseInt(this.value) <= 0) {

                this.style.border = "2px solid red";

            }

            else {

                this.style.border = "2px solid #198754";

            }

        });

    }
        /* =====================================
       Hero Typing Effect
    ===================================== */

    const heroTitle = document.querySelector(".hero-content h1");

    if (heroTitle) {

        const originalText = heroTitle.textContent;

        heroTitle.textContent = "";

        let index = 0;

        function typeWriter() {

            if (index < originalText.length) {

                heroTitle.textContent += originalText.charAt(index);

                index++;

                setTimeout(typeWriter, 35);

            }

        }

        typeWriter();

    }

    /* =====================================
       Travel Quote Rotation
    ===================================== */

    const travelQuote = document.getElementById("travelQuote");

    if (travelQuote) {

        const quotes = [

            "Discover Incredible India 🇮🇳",

            "Travel opens your heart and broadens your mind.",

            "Let AI plan your next unforgettable journey.",

            "Every destination has a unique story.",

            "Explore India's culture, food, and heritage."

        ];

        let quoteIndex = 0;

        travelQuote.textContent = quotes[0];

        setInterval(function () {

            quoteIndex++;

            if (quoteIndex >= quotes.length) {

                quoteIndex = 0;

            }

            travelQuote.style.opacity = 0;

            setTimeout(function () {

                travelQuote.textContent = quotes[quoteIndex];

                travelQuote.style.opacity = 1;

            }, 300);

        }, 4000);

    }

    /* =====================================
       Destination Search
    ===================================== */

    const destinationSearch =
        document.getElementById("destinationSearch");

    if (destinationSearch) {

        destinationSearch.addEventListener("keyup", function () {

            const keyword =
                this.value.toLowerCase().trim();

            const cards =
                document.querySelectorAll(".destination-card");

            cards.forEach(function (card) {

                const title =
                    card.querySelector("h4").textContent.toLowerCase();

                if (title.includes(keyword)) {

                    card.style.display = "block";

                }

                else {

                    card.style.display = "none";

                }

            });

        });

    }

    /* =====================================
       Hero Button Animation
    ===================================== */

    const heroButtons =
        document.querySelectorAll(".hero-buttons .btn");

    heroButtons.forEach(function (button) {

        button.addEventListener("mouseenter", function () {

            button.style.transform = "translateY(-5px) scale(1.05)";

        });

        button.addEventListener("mouseleave", function () {

            button.style.transform = "translateY(0px) scale(1)";

        });

    });

    /* =====================================
       Hero Image Floating Effect
    ===================================== */

    const heroImage =
        document.querySelector(".hero-image img");

    if (heroImage) {

        let angle = 0;

        setInterval(function () {

            angle += 0.05;

            heroImage.style.transform =
                "translateY(" +
                (Math.sin(angle) * 8) +
                "px)";

        }, 30);

    }

    /* =====================================
       Destination Card Hover
    ===================================== */

    document.querySelectorAll(".destination-card")
        .forEach(function (card) {

            card.addEventListener("mouseenter", function () {

                card.style.transform =
                    "translateY(-12px)";

            });

            card.addEventListener("mouseleave", function () {

                card.style.transform =
                    "translateY(0px)";

            });

        });
     /* =====================================
       Planner Card 3D Tilt Effect
    ===================================== */

    const plannerCard = document.querySelector(".planner-card");

    if (plannerCard) {

        plannerCard.addEventListener("mousemove", function (e) {

            const rect = plannerCard.getBoundingClientRect();

            const x = e.clientX - rect.left;

            const y = e.clientY - rect.top;

            const rotateX = ((y - rect.height / 2) / rect.height) * -10;

            const rotateY = ((x - rect.width / 2) / rect.width) * 10;

            plannerCard.style.transform =
                `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg)`;

        });

        plannerCard.addEventListener("mouseleave", function () {

            plannerCard.style.transform =
                "perspective(1000px) rotateX(0deg) rotateY(0deg)";

        });

    }

    /* =====================================
       Ripple Effect on Buttons
    ===================================== */

    document.querySelectorAll(".btn").forEach(function (button) {

        button.addEventListener("click", function (e) {

            const ripple = document.createElement("span");

            ripple.className = "ripple";

            const rect = button.getBoundingClientRect();

            ripple.style.left = (e.clientX - rect.left) + "px";

            ripple.style.top = (e.clientY - rect.top) + "px";

            button.appendChild(ripple);

            setTimeout(function () {

                ripple.remove();

            }, 600);

        });

    });

    /* =====================================
       Scroll Reveal Animation
    ===================================== */

    const revealElements = document.querySelectorAll(

        ".feature-card, .destination-card, .festival-card, .testimonial-card, .step-card"

    );

    const revealObserver = new IntersectionObserver(function (entries) {

        entries.forEach(function (entry) {

            if (entry.isIntersecting) {

                entry.target.classList.add("show-card");

                revealObserver.unobserve(entry.target);

            }

        });

    }, {

        threshold: 0.2

    });

    revealElements.forEach(function (element) {

        revealObserver.observe(element);

    });

    /* =====================================
       Mouse Glow Effect
    ===================================== */

    const glow = document.createElement("div");

    glow.id = "mouseGlow";

    document.body.appendChild(glow);

    document.addEventListener("mousemove", function (e) {

        glow.style.left = (e.clientX - 100) + "px";

        glow.style.top = (e.clientY - 100) + "px";

    });

    /* =====================================
       Festival Card Hover Animation
    ===================================== */

    document.querySelectorAll(".festival-card").forEach(function (card) {

        card.addEventListener("mouseenter", function () {

            card.style.transform = "translateY(-10px) scale(1.03)";

        });

        card.addEventListener("mouseleave", function () {

            card.style.transform = "translateY(0px) scale(1)";

        });

    });

    /* =====================================
       Feature Card Hover Animation
    ===================================== */

    document.querySelectorAll(".feature-card").forEach(function (card) {

        card.addEventListener("mouseenter", function () {

            card.style.boxShadow =
                "0 20px 50px rgba(0,0,0,0.18)";

        });

        card.addEventListener("mouseleave", function () {

            card.style.boxShadow =
                "0 10px 25px rgba(0,0,0,0.08)";

        });

    });

    /* =====================================
       Dashboard Card Hover
    ===================================== */

    document.querySelectorAll(".dashboard-card").forEach(function(card){

        card.addEventListener("mouseenter",function(){

            card.style.transform="translateY(-6px)";

        });

        card.addEventListener("mouseleave",function(){

            card.style.transform="translateY(0px)";

        });

    });

    /* =====================================
       Loading Screen Fade
    ===================================== */

    const loader = document.getElementById("loader");

    if(loader){

        window.addEventListener("load",function(){

            loader.style.opacity="0";

            setTimeout(function(){

                loader.style.display="none";

            },500);

        });

    }
        /* =====================================
       Scroll To Top Button
    ===================================== */

    const topBtn = document.createElement("button");

    topBtn.id = "topBtn";

    topBtn.innerHTML =
        '<i class="fa-solid fa-arrow-up"></i>';

    document.body.appendChild(topBtn);

    window.addEventListener("scroll", function () {

        if (window.scrollY > 400) {

            topBtn.style.display = "flex";

        }

        else {

            topBtn.style.display = "none";

        }

    });

    topBtn.addEventListener("click", function () {

        window.scrollTo({

            top: 0,

            behavior: "smooth"

        });

    });

    /* =====================================
       Active Navigation Link
    ===================================== */

    const sections =
        document.querySelectorAll("section[id]");

    const navLinks =
        document.querySelectorAll(".navbar-nav .nav-link");

    window.addEventListener("scroll", function () {

        let current = "";

        sections.forEach(function (section) {

            const sectionTop = section.offsetTop - 120;

            const sectionHeight = section.offsetHeight;

            if (window.scrollY >= sectionTop &&
                window.scrollY < sectionTop + sectionHeight) {

                current = section.getAttribute("id");

            }

        });

        navLinks.forEach(function (link) {

            link.classList.remove("active");

            const href = link.getAttribute("href");

            if (href === "#" + current) {

                link.classList.add("active");

            }

        });

    });

    /* =====================================
       Current Year
    ===================================== */

    const year = document.getElementById("currentYear");

    if (year) {

        year.textContent = new Date().getFullYear();

    }

    /* =====================================
       Utility Function
    ===================================== */

    function showToast(message) {

        const toast = document.createElement("div");

        toast.className = "custom-toast";

        toast.innerText = message;

        document.body.appendChild(toast);

        setTimeout(function () {

            toast.classList.add("show");

        }, 100);

        setTimeout(function () {

            toast.classList.remove("show");

            setTimeout(function () {

                toast.remove();

            }, 400);

        }, 2500);

    }

    window.showToast = showToast;

    /* =====================================
       Console Branding
    ===================================== */

    console.log(
        "%c🇮🇳 Welcome to YatraVerse AI",
        "color:#ff9933;font-size:22px;font-weight:bold;"
    );

    console.log(
        "%cAI Powered Smart Travel Planner",
        "color:#138808;font-size:15px;"
    );

    console.log(
        "%cBuilt with Flask • Gemini AI • JavaScript",
        "color:#0d6efd;font-size:13px;"
    );

});   // <-- End of DOMContentLoaded