
const tg = window.Telegram?.WebApp;

if (tg) {
    tg.ready();
    tg.expand();
}

let telegramUser = null;
let spins = 0;
let points = 0;
let invites = 0;
let rotation = 0;
let connected = false;
let spinning = false;

const API = "https://omadshou-api.onrender.com";

const prizes = [
    "20 000",
    "25 000",
    "30 000",
    "35 000",
    "40 000",
    "45 000",
    "50 000",
    "+1 O'YIN",
    "70 000",
    "50 000",
    "80 000",
    "BO'SH",
    "100 000",
    "150 000"
];
const labels = document.getElementById("labels");
const wheel = document.getElementById("wheel");

prizes.forEach((prize, index) => {
    const span = document.createElement("span");
    span.textContent = prize;

    const angle = index * (360 / 14) + (180 / 14);
    const radius = wheel.clientWidth * 0.36;

    span.style.position = "absolute";
    span.style.left = "50%";
    span.style.top = "50%";
    span.style.transform =
        `translate(-50%, -50%) rotate(${angle}deg) translateY(-${radius}px) rotate(-${angle}deg)`;

    labels.appendChild(span);
});

const spinButton = document.getElementById("spin");
const message = document.getElementById("message");

function update() {
    document.getElementById("spins").textContent = spins;
    document.getElementById("points").textContent = points;
    document.getElementById("invites").textContent = invites;
    document.getElementById("inviteCount").textContent = invites;
    document.getElementById("balancePoints").textContent = points;
}

async function connectBackend() {
    if (!tg || !tg.initData) {
        message.textContent = "O‘yinni Telegram ichidan oching.";
        spinButton.disabled = true;
        return;
    }

    try {
        const response = await fetch(API + "/api/me", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({initData: tg.initData})
        });

        if (!response.ok) {
            throw new Error("Tekshiruv xatosi");
        }

        const data = await response.json();

        telegramUser = data.user;
        spins = data.spins;
        points = data.points;
        connected = true;

        message.textContent =
            "Xush kelibsiz, " +
            (telegramUser.first_name || "foydalanuvchi") + "!";

        spinButton.disabled = false;
        update();

    } catch (error) {
        message.textContent = "Server bilan bog‘lanishda xatolik.";
        spinButton.disabled = true;
    }
}

document.querySelectorAll(".nav button").forEach(button => {
    button.addEventListener("click", () => {
        document.querySelectorAll(".nav button").forEach(item => {
            item.classList.toggle("active", item === button);
        });

        document.querySelectorAll(".page").forEach(page => {
            page.classList.toggle(
                "active",
                page.id === button.dataset.page
            );
        });
    });
});

spinButton.disabled = true;

spinButton.addEventListener("click", async () => {
    if (!connected || spinning) return;

    if (spins <= 0) {
        message.textContent = "Imkoniyat qolmadi!";
        return;
    }

    spinning = true;
    spinButton.disabled = true;
    message.textContent = "Server tekshirmoqda...";

    try {
        const response = await fetch(API + "/api/spin", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({initData: tg.initData})
        });

        const data = await response.json();

        if (!response.ok) {
            if (response.status === 400) {
                spins = 0;
                update();
                message.textContent = "Imkoniyat qolmadi!";
            } else {
                message.textContent = "Serverda xatolik yuz berdi.";
            }
            return;
        }

        spins = data.spins;

        const idx = Math.floor(Math.random() * prizes.length);
       rotation += 1440 + (360 / 14) * idx + Math.random() * 20;
        wheel.style.transform = `rotate(${rotation}deg)`;

        message.textContent = "Baraban aylanmoqda...";
        update();

        await new Promise(resolve => setTimeout(resolve, 4100));

        if (idx === 0) points += 1;
        if (idx === 2) points += 2;
        if (idx === 4) points += 3;

        message.textContent = "Natija: " + prizes[idx];
        update();

    } catch (error) {
        message.textContent = "Server bilan bog‘lanishda xatolik.";
    } finally {
        spinning = false;
        spinButton.disabled = !connected;
    }
});

document.getElementById("copy").addEventListener("click", async () => {
    try {
        await navigator.clipboard.writeText(
            document.getElementById("ref").value
        );
        alert("Matn nusxalandi");
    } catch (error) {
        alert("Referal havola hali ulanmagan.");
    }
});

document.getElementById("sendFeedback").addEventListener("click", () => {
    document.getElementById("feedbackMsg").textContent =
        "Fikr yuborish serverga ulangach ishlaydi.";
});

update();
connectBackend();
