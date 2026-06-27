let currentChatId = null;

let chats = {};

const API = "http://127.0.0.1:8000";

const STORAGE_KEY = "enterprise_kb_chats";

function genChatId() {

    return "chat_" + Date.now() + "_" + Math.random().toString(36).slice(2, 8);

}

// ======================
// 本地存储
// ======================

function saveChats() {

    localStorage.setItem(

        STORAGE_KEY,

        JSON.stringify({

            currentChatId,

            chats

        })

    );

}

function loadChats() {

    const cache = localStorage.getItem(STORAGE_KEY);

    if (!cache) return false;

    try {

        const obj = JSON.parse(cache);

        chats = obj.chats || {};

        currentChatId = obj.currentChatId;

        return Object.keys(chats).length > 0;

    }

    catch {

        return false;

    }

}

// ======================

window.onload = function () {

    if (loadChats()) {

        renderChatList();

        renderMessages();

    }

    else {

        newChat();

    }

    document
        .getElementById("question")
        .addEventListener("keydown", function (e) {

            if (e.key === "Enter" && !e.shiftKey) {

                e.preventDefault();

                ask();

            }

        });

};

function scrollBottom() {

    const div = document.getElementById("messages");

    div.scrollTop = div.scrollHeight;

}

// ======================

function renderChatList() {

    const list = document.getElementById("chat-list");

    let html = "";

    for (const id in chats) {

        const messages = chats[id].messages;

        const title =

            messages.length === 0

                ? "新的聊天"

                : messages[0].query.slice(0, 18);

        html += `

<div class="chat-item ${id === currentChatId ? "active" : ""}">

<span

style="flex:1;cursor:pointer"

onclick="switchChat('${id}')">

${title}

</span>

<button

class="delete-chat"

onclick="event.stopPropagation();deleteChat('${id}')">

×

</button>

</div>

`;

    }

    list.innerHTML = html;

}

function renderMessages() {

    const div = document.getElementById("messages");

    div.innerHTML = "";

    if (!chats[currentChatId]) return;

    chats[currentChatId].messages.forEach(item => {

        div.innerHTML += `

<div class="message user">

<div class="bubble">

${item.query}

</div>

</div>

<div class="message ai">

<div class="bubble">

${item.answer}

<div class="sources">

${buildSources(item.sources)}

</div>

</div>

</div>

`;

    });

    scrollBottom();

}

function buildSources(sources) {

    if (!sources) return "";

    let html = "";

    sources.forEach(s => {

        html += `

<div

class="source"

onclick="showChunk('${s.title}',${s.chunk})">

<span class="source-icon">📄</span>

<span>${s.title}</span>

<span class="source-chunk">

#${s.chunk}

</span>

</div>

`;

    });

    return html;

}

// ======================
// 新建聊天
// ======================

async function newChat() {

    const res = await fetch(

        API + "/new_chat",

        {

            method: "POST"

        }

    );

    const data = await res.json();

    const localId = genChatId();

    chats[localId] = {

        sessionId: data.session_id,

        messages: []

    };

    currentChatId = localId;

    saveChats();

    renderChatList();

    renderMessages();

}

// ======================
// 删除聊天
// ======================

function deleteChat(id) {

    if (!confirm("删除该聊天？")) return;

    delete chats[id];

    if (Object.keys(chats).length === 0) {

        newChat();

        return;

    }

    currentChatId = Object.keys(chats)[0];

    saveChats();

    renderChatList();

    renderMessages();

}

// ======================

function switchChat(id) {

    currentChatId = id;

    saveChats();

    renderChatList();

    renderMessages();

}

// ======================
// 提问
// ======================

async function ask() {

    const textarea = document.getElementById("question");

    const question = textarea.value.trim();

    if (!question) return;

    textarea.value = "";

    const activeChat = chats[currentChatId];

    // 先显示用户消息

    activeChat.messages.push({

        query: question,

        answer: "思考中...",

        sources: []

    });

    saveChats();

    renderMessages();

    const res = await fetch(

        API + "/chat",

        {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify({

                query: question,

                session_id: activeChat.sessionId

            })

        }

    );

    const data = await res.json();

    activeChat.sessionId = data.session_id;

    activeChat.messages.pop();

    activeChat.messages.push({

        query: data.query,

        answer: data.answer,

        sources: data.sources

    });

    saveChats();

    renderChatList();

    renderMessages();

}

// ======================
// 查看chunk
// ======================

async function showChunk(title, chunk) {

    const res = await fetch(

        `${API}/chunk?title=${encodeURIComponent(title)}&chunk=${chunk}`

    );

    const data = await res.json();

    document.getElementById("chunk-content").innerText = data.content;

    document.getElementById("modal").style.display = "block";

}

// ======================
// 查看整个文档
// ======================

async function showDocument(title) {

    const res = await fetch(

        `${API}/document?title=${encodeURIComponent(title)}`

    );

    const data = await res.json();

    document.getElementById("chunk-content").innerText = data.content;

    document.getElementById("modal").style.display = "block";

}

// ======================

function closeModal() {

    document.getElementById("modal").style.display = "none";

}

window.onclick = function (event) {

    const modal = document.getElementById("modal");

    if (event.target === modal) {

        modal.style.display = "none";

    }

};

// ======================
// PDF拖拽上传
// ======================

document.addEventListener("dragover", function (e) {

    e.preventDefault();

});

document.addEventListener("drop", async function (e) {

    e.preventDefault();

    const file = e.dataTransfer.files[0];

    if (!file) return;

    if (!file.name.endsWith(".pdf")) {

        alert("只能上传PDF");

        return;

    }

    const form = new FormData();

    form.append("file", file);

    alert("开始上传并建立索引，请稍候...");

    const res = await fetch(

        API + "/upload_pdf",

        {

            method: "POST",

            body: form

        }

    );

    const data = await res.json();

    alert(data.message);

});

// ======================
// Ctrl+N 新建聊天
// ======================

document.addEventListener("keydown", function(e){

    if(e.ctrlKey && e.key==="n"){

        e.preventDefault();

        newChat();

    }

});

// =========================
// 上传PDF
// =========================

const dropZone = document.getElementById("drop-zone");
const fileInput = document.getElementById("pdfFile");

if (dropZone) {

    dropZone.addEventListener("dragover", function(e){

        e.preventDefault();

        dropZone.classList.add("drag");

    });

    dropZone.addEventListener("dragleave", function(){

        dropZone.classList.remove("drag");

    });

    dropZone.addEventListener("drop", function(e){

        e.preventDefault();

        dropZone.classList.remove("drag");

        if(e.dataTransfer.files.length){

            uploadPdf(e.dataTransfer.files[0]);

        }

    });

}

if(fileInput){

    fileInput.onchange=function(){

        if(this.files.length){

            uploadPdf(this.files[0]);

        }

    }

}

async function uploadPdf(file){

    if(!file.name.endsWith(".pdf")){

        alert("请选择PDF");

        return;

    }

    const form=new FormData();

    form.append("file",file);

    const btn=document.querySelector(".send-btn");

    btn.disabled=true;

    btn.innerText="上传中...";

    try{

        const res=await fetch(

            API+"/upload",

            {

                method:"POST",

                body:form

            }

        );

        const data=await res.json();

        alert(

            `上传成功！\n\n文件：${data.filename}\nChunk：${data.chunks}`

        );

    }

    catch(e){

        alert("上传失败");

        console.error(e);

    }

    finally{

        btn.disabled=false;

        btn.innerText="发送";

    }

}