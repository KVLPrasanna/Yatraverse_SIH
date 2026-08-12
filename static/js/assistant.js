const chatBox=document.getElementById("chatBox");

async function sendMessage(){

const input=document.getElementById("message");

const text=input.value.trim();

if(text==="") return;

chatBox.innerHTML+=
`<div class="user"><span>${text}</span></div>`;

input.value="";

chatBox.scrollTop=chatBox.scrollHeight;

const response=await fetch("/chat",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({

message:text

})

});

const result=await response.json();

let reply = result.reply;

// Remove markdown
reply = reply
.replace(/\*\*(.*?)\*\*/g, "<b>$1</b>")
.replace(/\*(.*?)\*/g, "<i>$1</i>")
.replace(/`(.*?)`/g, "$1")
.replace(/^#+\s/gm, "")
.replace(/\n/g, "<br>");

chatBox.innerHTML +=
`
<div class="message ai">

    <div class="avatar">

        🤖

    </div>

    <div class="bubble">

        ${reply}

    </div>

</div>
`;

chatBox.scrollTop=chatBox.scrollHeight;

}

document.getElementById("message")
.addEventListener("keypress",function(e){

if(e.key==="Enter"){

sendMessage();

}

});