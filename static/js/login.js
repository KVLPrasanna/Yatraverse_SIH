const button = document.getElementById("loginBtn");

const plane = document.getElementById("plane");

button.onclick = () => {

    const name = document.getElementById("name").value.trim();

    const email = document.getElementById("email").value.trim();

    const city = document.getElementById("city").value.trim();

    if(name==="" || email==="" || city===""){

        alert("Please fill all details.");

        return;

    }

    plane.style.display="block";

    plane.animate(

        [

            {

                left:"-150px",

                top:"60%",

                transform:"rotate(0deg)"

            },

            {

                left:"40%",

                top:"40%",

                transform:"rotate(-10deg)"

            },

            {

                left:"110%",

                top:"15%",

                transform:"rotate(-20deg)"

            }

        ],

        {

            duration:3000,

            easing:"ease-in-out",

            fill:"forwards"

        }

    );

    setTimeout(()=>{

        window.location="/home";

    },3000);

}